"""Prepare review-only UI dependency replacements and rollback bytes outside the checkout.
No apply, commit, push, build, install or publish operation is provided.
"""
import argparse
from contextlib import nullcontext
import importlib.util
import io
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
import tempfile
import zipfile
import xml.etree.ElementTree as ET
from file_scope_lease import file_scope_lease

SPEC = importlib.util.spec_from_file_location('verifier', Path(__file__).with_name('verify-unified-adoption.py'))
V = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(V)


def require(ok, message):
    V.require(ok, message)


def safe_path(value):
    p = PurePosixPath(value)
    require(not p.is_absolute() and p.parts and '..' not in p.parts and '\\' not in value and ':' not in value, 'Unsafe path')
    return p


def git_blob(root, path, expected):
    p = safe_path(path)
    entry = V.git(root, 'ls-tree', 'HEAD', '--', str(p)).split()
    require(len(entry) >= 3 and entry[0] in ('100644', '100755') and entry[2] == expected, 'Unexpected committed file: ' + path)
    return subprocess.check_output(['git', '--no-optional-locks', '-C', str(root), 'cat-file', 'blob', expected], timeout=30)


def replace_pin(data, old, new):
    require(re.fullmatch(r'[0-9a-f]{64}', old) and re.fullmatch(r'[0-9a-f]{64}', new) and old != new, 'Invalid hash pin')
    # Preserve the exact encoding, newline convention and all other source bytes.
    pattern = re.compile(old.encode('ascii'), re.I)
    updated, count = pattern.subn(lambda m: new.upper().encode('ascii') if m[0].isupper() else new.encode('ascii'), data)
    require(count == 1, 'Expected exactly one old hash pin')
    ET.fromstring(data)
    ET.fromstring(updated)
    return updated


def stage(root, row, lock, archive, wpf_archive):
    receipt = V.verify(archive, lock)
    V.preflight(root, row, receipt)
    require(not V.git(root, 'status', '--porcelain', '--untracked-files=normal'), 'Checkout has untracked or modified files')
    p = lock['provider']
    with zipfile.ZipFile(io.BytesIO(archive)) as z:
        inner = z.read(p['artifact']['inner_zip'])
    with zipfile.ZipFile(io.BytesIO(inner)) as z:
        payload = V.members(z, p['required_members'])
    changes = {}
    original = {}
    files = row.get('baseline_files', [])
    targets = row.get('candidate_members', [])
    if not targets:
        return changes, original, dict(scope='NO_BINARY_REPLACEMENT', candidate_hashes={}, source=row['source'])
    candidates = [f for f in files if f.get('sha256') and PurePosixPath(f['path']).name in targets]
    require(len(candidates) == 1, 'Expected one primary DLL baseline')
    dll = candidates[0]
    name = PurePosixPath(dll['path']).name
    projects = [f for f in files if f['path'].endswith('.csproj') or f['path'].endswith('Directory.Build.targets')]
    old_hash = dll['sha256']
    new_hash = receipt['members'][name]
    found = []
    for f in projects:
        data = git_blob(root, f['path'], f['git_blob'])
        if re.search(old_hash.encode('ascii'), data, re.I):
            found.append((f['path'], data))
    require(len(found) == 1, 'Expected one primary project hash-pin file')
    project, project_bytes = found[0]
    original[project] = project_bytes
    changes[project] = replace_pin(project_bytes, old_hash, new_hash)
    original[dll['path']] = git_blob(root, dll['path'], dll['git_blob'])
    require(V.sha(original[dll['path']]) == old_hash, 'Committed DLL SHA-256 mismatch')
    changes[dll['path']] = payload[name]
    if name == 'Opsis.UI.Wpf.dll':
        require(wpf_archive is not None, 'Exact standalone WPF archive required')
        wp = V.verify_wpf_candidate(wpf_archive, lock, receipt)
        with zipfile.ZipFile(io.BytesIO(wpf_archive)) as z:
            with zipfile.ZipFile(io.BytesIO(z.read(p['wpf_candidate_artifact']['inner_zip']))) as w:
                manifest = w.read('manifest.json')
        manifests = [f for f in files if f['path'].endswith('/Opsis.UI.Wpf.manifest.json')]
        require(len(manifests) == 1, 'Expected existing WPF manifest baseline')
        f = manifests[0]
        original[f['path']] = git_blob(root, f['path'], f['git_blob'])
        changes[f['path']] = manifest
        for f in files:
            if f['path'] == '.opsis/wpf061-candidate-lock.json':
                original[f['path']] = git_blob(root, f['path'], f['git_blob'])
                changes[f['path']] = (json.dumps(wp['candidate_lock'], indent=2) + '\n').encode('utf-8')
    return changes, original, dict(scope='PRIMARY_DEPENDENCY_FILES_ONLY', source=row['source'], candidate_hashes={name:receipt['members'][name]}, remaining=row['next_action'])


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    for option in ('archive', 'lock', 'plan', 'checkout', 'output'):
        ap.add_argument('--' + option, type=Path, required=True)
    ap.add_argument('--wpf-archive', type=Path)
    ap.add_argument('--consumer', required=True)
    ap.add_argument('--lease-registry', type=Path, help='Shared local coordination directory outside checkout')
    ap.add_argument('--lease-repository', help='Canonical owner/repository identity used by all cooperating workers')
    ap.add_argument('--lease-wait', type=float, default=0)
    a = ap.parse_args()
    lock = json.loads(a.lock.read_text(encoding='utf-8'))
    plan = json.loads(a.plan.read_text(encoding='utf-8'))
    require(plan['provider_source'] == lock['provider']['source'], 'Plan/provider mismatch')
    rows = [r for r in plan['consumers'] if r['id'] == a.consumer]
    require(len(rows) == 1, 'Unknown or duplicate consumer')
    root = a.checkout.resolve()
    output = a.output.resolve()
    require(not output.exists() and not output.is_relative_to(root) and not root.is_relative_to(output), 'Output must be new and outside checkout')
    for f in (a.archive, a.wpf_archive):
        if f is not None:
            require(f.stat().st_size <= 32 * 1024 * 1024, 'Archive too large')
    require(bool(a.lease_registry) == bool(a.lease_repository), 'Specify both lease registry and repository')
    require(a.lease_registry or a.lease_wait == 0, 'Lease wait requires registry')
    if a.lease_registry:
        registry = a.lease_registry.resolve()
        require(not registry.is_relative_to(root) and not root.is_relative_to(registry), 'Lease registry must be separate from checkout')
        paths = [f['path'] for f in rows[0].get('baseline_files', [])]
        lease = file_scope_lease(registry, a.lease_repository, paths, wait_seconds=a.lease_wait)
    else:
        lease = nullcontext(())
    with lease:
        changes, original, scope = stage(root, rows[0], lock, a.archive.read_bytes(), a.wpf_archive.read_bytes() if a.wpf_archive else None)
    require(set(changes) == set(original), 'Incomplete rollback set')
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent, prefix='.opsis-stage-') as tmp:
        result = Path(tmp) / 'preview'
        result.mkdir()
        for folder, data in (('proposed', changes), ('rollback', original)):
            for path, content in data.items():
                target = result / folder / safe_path(path)
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(content)
        manifest = dict(status='REVIEW_ONLY_NOT_APPROVED', production_write=False, publication='BLOCKED', consumer=a.consumer, provider=lock['provider']['source'], **scope, files={path:dict(before=V.sha(original[path]), after=V.sha(changes[path])) for path in sorted(changes)})
        (result / 'receipt.json').write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')
        require(not output.exists(), 'Output already exists')
        result.rename(output)
    print(json.dumps(manifest, indent=2))


if __name__ == '__main__':
    main()

"""Read-only verification of the frozen Opsis.UI Actions archive and adoption baselines.
No extraction, downloads, repository writes, builds, publication or pin changes.
"""
import argparse
import hashlib
import io
import json
from pathlib import Path
import subprocess
import zipfile


def require(ok, message):
    if not ok:
        raise ValueError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def members(z, names):
    rows = z.infolist()
    require(len(rows) == len(names) and set(z.namelist()) == set(names), 'Unexpected or duplicate archive members')
    require(all(not r.is_dir() and r.file_size <= 16 * 1024 * 1024 for r in rows), 'Invalid archive member')
    return {name: z.read(name) for name in names}


def verify(archive, lock):
    p = lock['provider']
    a = p['artifact']
    require(len(archive) <= 32 * 1024 * 1024 and sha(archive) == a['sha256'], 'Outer archive SHA-256 mismatch')
    name = a['inner_zip']
    with zipfile.ZipFile(io.BytesIO(archive)) as z:
        outer = members(z, [name, name + '.sha256', 'manifest.json'])
    inner = outer[name]
    require(sha(inner) == a['inner_sha256'] and outer[name + '.sha256'].decode('ascii').split() == [sha(inner), name], 'Inner ZIP SHA-256 mismatch')
    with zipfile.ZipFile(io.BytesIO(inner)) as z:
        payload = members(z, p['required_members'])
    require(payload['manifest.json'] == outer['manifest.json'], 'Manifest mismatch')
    manifest = json.loads(payload['manifest.json'])
    expected = dict(schema=1, source=p['source'], version=p['version'], wpfVersion=p['wpf_version'], runs=p['runs'], hostSource=p['host_source'], status=p['status'], physicalAcceptance='NOT_TESTED', files=p['member_sha256'])
    require(manifest == expected, 'Manifest identity mismatch')
    require(set(manifest['files']) == set(payload) - {'manifest.json'}, 'Manifest member mismatch')
    for name, digest in manifest['files'].items():
        require(sha(payload[name]) == digest, 'Payload hash mismatch: ' + name)
        if name.endswith('.dll'):
            require(payload[name][:2] == b'MZ', 'Invalid PE prefix: ' + name)
    return dict(source=p['source'], outer_sha256=sha(archive), inner_sha256=sha(inner), members=manifest['files'], physicalAcceptance='NOT_TESTED', publication='BLOCKED')


def git(root, *args):
    return subprocess.check_output(['git', '--no-optional-locks', '-C', str(root), *args], text=True, timeout=30).strip()


def preflight(root, row, receipt):
    require(Path(git(root, 'rev-parse', '--show-toplevel')).resolve() == root.resolve(), 'Specify checkout root')
    require(git(root, 'rev-parse', 'HEAD') == row['source'], 'Consumer HEAD changed; review before promotion')
    require(not git(root, 'status', '--porcelain', '--untracked-files=no'), 'Tracked consumer changes present')
    for f in row.get('baseline_files', []):
        path = root / f['path']
        require(path.resolve().is_relative_to(root.resolve()) and path.is_file(), 'Missing or unsafe baseline: ' + f['path'])
        if 'sha256' in f:
            require(sha(path.read_bytes()) == f['sha256'], 'Baseline SHA-256 mismatch: ' + f['path'])
        if 'git_blob' in f:
            entry = git(root, 'ls-tree', 'HEAD', '--', f['path'])
            require(len(entry.split()) >= 3 and entry.split()[2] == f['git_blob'], 'Baseline Git blob mismatch: ' + f['path'])
    targets = {name: receipt['members'][name] for name in row.get('candidate_members', [])}
    return dict(id=row['id'], baseline='PASS', candidate_hashes=targets, next_action=row['next_action'], production_write=False)


def verify_wpf_candidate(archive, lock, receipt):
    p = lock['provider']
    a = p['wpf_candidate_artifact']
    require(receipt['source'] == p['source'], 'Unified source mismatch')
    require(len(archive) <= 32 * 1024 * 1024 and sha(archive) == a['sha256'], 'WPF outer archive SHA-256 mismatch')
    name = a['inner_zip']
    with zipfile.ZipFile(io.BytesIO(archive)) as z:
        outer = members(z, [name, name + '.sha256', 'candidate/manifest.json'])
    inner = outer[name]
    require(sha(inner) == a['inner_sha256'] and outer[name + '.sha256'].decode('ascii').split() == [sha(inner), name], 'WPF inner ZIP SHA-256 mismatch')
    with zipfile.ZipFile(io.BytesIO(inner)) as z:
        payload = members(z, ['LICENSE', 'manifest.json', 'Opsis.UI.Wpf.dll', 'Opsis.UI.Wpf.dll.sha256', 'resource-audit.json', 'smoke.txt'])
    require(payload['manifest.json'] == outer['candidate/manifest.json'], 'WPF manifest mismatch')
    m = json.loads(payload['manifest.json'].decode('utf-8-sig'))
    dll = payload['Opsis.UI.Wpf.dll']
    digest = sha(dll)
    require(m['schema'] == 1 and m['source'] == p['source'] and str(m['run']) == p['runs']['wpf'] and m['status'] == 'verified-candidate', 'WPF candidate identity mismatch')
    require(m['targetFramework'] == 'net11.0-windows' and m['assemblyName'] == 'Opsis.UI.Wpf' and m['assemblyVersion'] == p['wpf_abi'] and m['fileVersion'] == p['wpf_abi'] and m['version'] == p['wpf_version'], 'WPF assembly identity mismatch')
    require(dll[:2] == b'MZ' and digest == m['sha256'] == receipt['members']['Opsis.UI.Wpf.dll'] and sha(payload['LICENSE']) == receipt['members']['LICENSE'], 'WPF payload differs from unified package')
    require(payload['Opsis.UI.Wpf.dll.sha256'].decode('ascii').split() == [digest, 'Opsis.UI.Wpf.dll'], 'WPF DLL checksum mismatch')
    return dict(status='PREVIEW_ONLY', production_write=False, publication='BLOCKED', candidate_lock=dict(source=p['source'], zipSha256=sha(inner), dllSha256=digest, run=int(p['runs']['wpf']), artifact=a['id'], artifactSha256=sha(archive), distribution='CI artifact, not stable release'))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--archive', type=Path, required=True)
    ap.add_argument('--lock', type=Path, required=True)
    ap.add_argument('--wpf-archive', type=Path, help='Verify exact independent WPF artifact and preview its candidate lock')
    ap.add_argument('--plan', type=Path)
    ap.add_argument('--consumer')
    ap.add_argument('--checkout', type=Path)
    args = ap.parse_args()
    lock = json.loads(args.lock.read_text(encoding='utf-8'))
    require(args.archive.stat().st_size <= 32 * 1024 * 1024, 'Archive too large')
    receipt = verify(args.archive.read_bytes(), lock)
    if args.wpf_archive:
        require(args.wpf_archive.stat().st_size <= 32 * 1024 * 1024, 'WPF archive too large')
        receipt['wpf_candidate'] = verify_wpf_candidate(args.wpf_archive.read_bytes(), lock, receipt)
    if args.consumer or args.checkout or args.plan:
        require(args.consumer and args.checkout and args.plan, 'Specify plan, consumer and checkout together')
        plan = json.loads(args.plan.read_text(encoding='utf-8'))
        require(plan['provider_source'] == receipt['source'], 'Plan provider mismatch')
        rows = [r for r in plan['consumers'] if r['id'] == args.consumer]
        require(len(rows) == 1, 'Unknown or duplicate consumer')
        receipt['consumer'] = preflight(args.checkout, rows[0], receipt)
    print(json.dumps(receipt, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()

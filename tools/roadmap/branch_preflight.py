"""Read-only remote preflight; local Git object/ref fetch only.

Exact path comparison across all remote heads, without GitHub compare truncation.
Does not authorize editing, acquire a distributed lock or merge anything.
"""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import subprocess
import sys
import unicodedata

def run(args, cwd, timeout=180):
    p = subprocess.run(args, cwd=cwd, stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE, timeout=timeout, check=False)
    if p.returncode:
        raise RuntimeError(f'{args[0]} {args[1]} exited {p.returncode}')
    return p.stdout

def git(clone, *args):
    return run(['git', *args], clone)

def folded(path):
    return unicodedata.normalize('NFC', path).casefold()

def remote_heads(clone):
    out = {}
    for line in git(clone, 'ls-remote', '--heads', 'origin').decode('utf-8').splitlines():
        sha, ref = line.split('\t', 1)
        if not ref.startswith('refs/heads/') or not re.fullmatch(r'[0-9a-f]{40,64}', sha):
            raise ValueError('invalid remote ref')
        name = ref[len('refs/heads/'):]
        if name in out:
            raise ValueError('duplicate remote ref')
        out[name] = sha
    if not out:
        raise ValueError('empty remote refs')
    return out

def prs(clone, repo):
    raw = run(['gh', 'api', '--paginate', '--slurp',
               f'repos/{repo}/pulls?state=open&per_page=100'], clone)
    pages = json.loads(raw)
    if not isinstance(pages, list) or any(not isinstance(page, list) for page in pages):
        raise ValueError('invalid PR pagination')
    rows = []
    for page in pages:
        for p in page:
            rows.append({'number': p['number'], 'head': p['head']['ref'],
                         'headSha': p['head']['sha'], 'base': p['base']['ref'],
                         'baseSha': p['base']['sha'], 'draft': p['draft'],
                         'headRepository': (p['head']['repo'] or {}).get('full_name')})
    rows.sort(key=lambda x: x['number'])
    if len({r['number'] for r in rows}) != len(rows):
        raise ValueError('duplicate PR records')
    return rows

def changed(clone, left, right):
    raw = git(clone, 'diff', '--name-only', '--no-renames', '-z', left, right, '--')
    return {p.decode('utf-8', errors='surrogateescape') for p in raw.split(b'\0') if p}

def scan(clone, repo, target, paths):
    if not re.fullmatch(r'[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+', repo):
        raise ValueError('invalid repo')
    origin = git(clone, 'remote', 'get-url', 'origin').decode().strip()
    allowed = (f'https://github.com/{repo}', f'https://github.com/{repo}.git',
               f'git@github.com:{repo}', f'git@github.com:{repo}.git',
               f'ssh://git@github.com/{repo}', f'ssh://git@github.com/{repo}.git')
    if origin.casefold() not in {v.casefold() for v in allowed}:
        raise ValueError('origin does not match explicit GitHub repository')
    if git(clone, 'rev-parse', '--is-shallow-repository').strip() != b'false':
        raise ValueError('full clone required')
    if any(not p or p.startswith('/') or '\\' in p or
           any(x in ('', '.', '..') for x in p.split('/')) for p in paths):
        raise ValueError('intended paths must be canonical repo-relative file paths')
    before, initial_prs = remote_heads(clone), prs(clone, repo)
    if target not in before:
        raise ValueError('unknown target')
    # The + is a LOCAL tracking-ref refresh only, never a remote force push.
    git(clone, 'fetch', '--no-tags', '--no-recurse-submodules', 'origin',
        '+refs/heads/*:refs/remotes/origin/*')
    target_sha = before[target]
    grouped = {}
    for name, sha in before.items():
        grouped.setdefault(sha, []).append(name)
    intended = {folded(p) for p in paths}
    rows, blockers = [], []
    for sha, aliases in sorted(grouped.items()):
        row = {'head': sha, 'branches': sorted(aliases)}
        try:
            for name in aliases:
                local = git(clone, 'rev-parse', '--verify',
                            'refs/remotes/origin/' + name).decode().strip()
                if local != sha:
                    raise ValueError('tracking ref moved during fetch')
            if sha == target_sha:
                row.update(state='same-head', ahead=0, behind=0, overlaps=[])
            else:
                bases = git(clone, 'merge-base', '--all', target_sha, sha).decode().splitlines()
                if len(bases) != 1:
                    raise ValueError('multiple/no merge bases require manual reconciliation')
                behind, ahead = map(int, git(clone, 'rev-list', '--left-right', '--count',
                                             target_sha + '...' + sha).split())
                delta = changed(clone, bases[0], sha)
                ours = changed(clone, bases[0], target_sha)
                overlaps = sorted(p for p in delta if folded(p) in intended)
                ours_folded = {folded(p) for p in ours}
                shared = sorted(p for p in delta if folded(p) in ours_folded)
                row.update(state='ancestor' if not ahead else 'requires-disposition',
                           base=bases[0], ahead=ahead, behind=behind,
                           changedPathCount=len(delta), overlaps=overlaps,
                           bothChangedPaths=shared)
                if ahead and (overlaps or shared):
                    blockers.append({'head': sha, 'reason': 'overlapping source requires review'})
        except (RuntimeError, ValueError) as e:
            row.update(state='unresolved', error=str(e))
            blockers.append({'head': sha, 'reason': str(e)})
        rows.append(row)
    for p in initial_prs:
        if p['headSha'] not in grouped:
            blockers.append({'pr': p['number'], 'reason': 'PR head not in scanned repository refs'})
    after, final_prs = remote_heads(clone), prs(clone, repo)
    if before != after or initial_prs != final_prs:
        blockers.append({'reason': 'remote branch or PR state changed during scan; repeat'})
    return {'schema': 1, 'utc': datetime.now(timezone.utc).isoformat(),
            'repo': repo, 'target': target, 'targetSha': target_sha,
            'intendedPaths': paths, 'heads': before, 'openPRs': initial_prs,
            'distinctHeads': rows, 'blockers': blockers,
            'allBranchesReconciled': False, 'remoteWrites': False,
            'reviewRequired': True, 'distributedLock': False}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', required=True)
    parser.add_argument('--clone', type=Path, required=True)
    parser.add_argument('--target', required=True)
    parser.add_argument('--path', action='append', required=True)
    parser.add_argument('--output', type=Path, required=True)
    a = parser.parse_args()
    if a.output.exists() or a.output.is_symlink():
        raise ValueError('new receipt path required')
    result = scan(a.clone.resolve(), a.repo, a.target, a.path)
    with a.output.open('x', encoding='utf-8') as f:
        json.dump(result, f, ensure_ascii=True, indent=2)
        f.write('\n')
    return 2 if result['blockers'] else 0

if __name__ == '__main__':
    sys.exit(main())

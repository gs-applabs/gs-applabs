from pathlib import Path
import json,collections
r=Path(__file__).resolve().parent
x=json.loads((r/'TASKS.json').read_text(encoding='utf-8'))
p=x['packages']; ids={a['id'] for a in p}
assert len(p)==len(ids)==104
c=[v for a in p for v in a['criteria']]
assert len(c)==len({v['id'] for v in c})==312
assert collections.Counter(v['state'] for v in c)=={'verified':112,'implemented':13,'unassessed':187}
assert all(set(a['dependsOn'])<=ids for a in p)
assert all(a['originalPackageAcceptance']=='NOT_FULLY_CERTIFIED' for a in p)
t=[v for a in p for v in a['execution']]
assert len(t)==len({v['id'] for v in t})
assert all(v['owner'] in ('CLAUDE','CHATGPT','READ_ONLY') for v in t)
assert all(v.get('countsAsAdditionalCriterion') is False for v in t if v['owner']=='CHATGPT')
s=json.loads((r/'REPOSITORY-LOCK.json').read_text(encoding='utf-8'))
assert len({v['repo'] for v in s['observed']})==16
print('PASS: structural checks 104 packages, 312 criteria, dependency references, unique routes, 16 repositories; NOT product certification.')

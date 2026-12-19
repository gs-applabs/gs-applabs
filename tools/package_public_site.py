"""Assemble only approved website files; hash every distributable file."""
from pathlib import Path
import hashlib,json,shutil,subprocess,sys,os
from build_site_seo import build as build_seo
from sync_site_downloads import sync as sync_downloads
from build_verified_icons import build as build_verified_icons
from build_home_captures import build as build_home_captures
from prerender_home import build as prerender_home
ROOT=Path(__file__).resolve().parents[1]
OUT=Path(sys.argv[1]).resolve()
assert not OUT.exists(), "Use a new empty staging directory"
data=json.loads((ROOT/'product-features.js').read_text(encoding='utf-8').split('=',1)[1].strip().rstrip(';'))
slugs={'crawler','chronikologio','opsis','gearwin','media','kombos','hellenika','world-literature','enfia','opsis-ui'}
assert set(data)==slugs
pages={'index.html','support.html','showcase.html','features.html','features/index.html'}|{p for s in slugs for p in (s+'.html',s+'/index.html')}
files=pages|{'site.css','product.css','site.js','product.js','product-features.js','feature-explorer.js','catalog.js','release-data.js','site.webmanifest','site-worker.js','offline-guide.html','.nojekyll'}
tracked=subprocess.check_output(['git','ls-files','-z','--','assets'],cwd=ROOT).decode().split('\0')
for name in filter(None,tracked):
    p=Path(name)
    if p.suffix.lower() in {'.svg','.webp','.gif','.mp4'} and p.parts[1] not in {'feature-demos','intro-r7'}:files.add(name)
manifest='assets/feature-demos/manifest.json'
media=json.loads((ROOT/manifest).read_text(encoding='utf-8'))
expected={(s,f[0]) for s,a in data.items() for f in a['features']}
assert len(media)==len(expected) and {(m['product'],m['feature']) for m in media}==expected
files.add(manifest)
for item in media:
    stem='assets/feature-demos/'+item['product']+'/'+item['feature']
    assert item['video']==stem+'.webm' and item['poster']==stem+'.webp'
    assert item['mp4']==stem+'.mp4'
    for k in ('video','poster','mp4'):files.add(item[k])
    assert (ROOT/item['mp4']).stat().st_size==item['mp4_bytes']
    assert (ROOT/item['video']).stat().st_size==item['bytes']
OUT.mkdir(parents=True)
inventory=[]
for name in sorted(files):
    source=ROOT/name
    assert source.is_file() and source.resolve().is_relative_to(ROOT) and not source.is_symlink(),name
    target=OUT/name;target.parent.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(source,target)
    if name=='site-worker.js':
        guide_digest=hashlib.sha256((ROOT/'offline-guide.html').read_bytes()).hexdigest()[:20]
        worker=target.read_text(encoding='utf-8')
        assert "prefix+'r41-1'" in worker
        target.write_text(worker.replace("prefix+'r41-1'","prefix+'"+guide_digest+"'"),encoding='utf-8')
files |= build_verified_icons(OUT)
files |= build_home_captures(OUT)
sync_downloads(OUT,pages)
files |= build_seo(OUT,os.environ.get('GS_SITE_BASE_URL') or None)
prerender_home(OUT)
for name in sorted(files):
    payload=(OUT/name).read_bytes()
    inventory.append({'path':name,'bytes':len(payload),'sha256':hashlib.sha256(payload).hexdigest()})
report={'schema':1,'source_commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),'products':len(slugs),'features':len(expected),'files':inventory}
(OUT/'site-manifest.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
assert {p.relative_to(OUT).as_posix() for p in OUT.rglob('*') if p.is_file()}==files|{'site-manifest.json'}
for item in inventory:assert hashlib.sha256((OUT/item['path']).read_bytes()).hexdigest()==item['sha256']
print('PASS: public package allowlist,',len(inventory),'SHA-256 file records,',len(expected),'feature videos and posters')

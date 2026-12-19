"""Local lightweight copies of the seven existing pinned homepage captures.

The original full-resolution captures remain in the feature registry and guides.
Only exact existing homepage img src attributes are changed in the staged site.
"""
from pathlib import Path
import json,re,hashlib
from PIL import Image
from build_feature_videos import DATA,load
SELECTION=(('opsis','wallpapers'),('gearwin','dashboard'),('media','enhancer'),
           ('crawler','news'),('chronikologio','daily'),('hellenika','reading'),('kombos','catalog'))
def build(root):
    page=root/'index.html'
    html=page.read_text(encoding='utf-8')
    outputs=set();evidence=[]
    for slug,ident in SELECTION:
        app=DATA[slug];feature=next(f for f in app['features'] if f[0]==ident)
        shot=feature[9][0][0]
        prefix,_,rest=shot.partition('/')
        override=app.get('captureOverrides',{}).get(prefix)
        ref=override['ref'] if override else app['ref']
        path=override['directory']+rest if override else 'docs/product-snapshots/'+shot
        url='https://raw.githubusercontent.com/gs-applabs/'+app['repo']+'/'+ref+'/'+path
        image=load(app,shot)
        original_size=image.size
        image.thumbnail((960,720),Image.Resampling.LANCZOS)
        name='assets/home-captures/'+slug+'-'+ident+'.webp'
        target=root/name;target.parent.mkdir(parents=True,exist_ok=True)
        for quality in (86,80,74,68):
            image.save(target,format='WEBP',quality=quality,method=6)
            if target.stat().st_size<=300*1024:break
        assert target.stat().st_size<=300*1024, name
        with Image.open(target) as check:
            assert check.format=='WEBP' and check.size==image.size
        pattern=r'(<img\b[^>]*?\bsrc=")'+re.escape(url)+r'(")'
        html,n=re.subn(pattern,lambda m:m[1]+name+m[2],html)
        assert n==(2 if slug=='opsis' else 1),(slug,n)
        outputs.add(name)
        evidence.append({'product':slug,'feature':ident,'source':url,'source_dimensions':list(original_size),
                         'preview':name,'dimensions':list(image.size),'bytes':target.stat().st_size,
                         'sha256':hashlib.sha256(target.read_bytes()).hexdigest()})
    page.write_text(html,encoding='utf-8')
    manifest='assets/home-captures/manifest.json'
    (root/manifest).write_text(json.dumps(evidence,indent=2)+'\n',encoding='utf-8')
    outputs.add(manifest)
    print('PASS: seven pinned local home captures;',sum(r['bytes'] for r in evidence),'bytes; full originals retained in guides')
    return outputs

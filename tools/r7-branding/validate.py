from pathlib import Path as P
import argparse, subprocess as sp, json, hashlib, zipfile
from fractions import Fraction
from PIL import Image, ImageChops

parser=argparse.ArgumentParser(description='Validate rendered R7 review media, not installed acceptance')
parser.add_argument('scope',choices=['GearWin','all'])
scope=parser.parse_args().scope
root=P('spectrum')
expected={'GearWin'} if scope=='GearWin' else {'HELLENIKA','Literature','OPSIS','GearWin','Media-Suite','Crawler','Kombos','Chronikologio','ENFIA-Pro'}
files=sorted(root.glob('*.mp4'))
assert {f.stem for f in files}==expected
assert {p.stem for p in (root/'posters').glob('*.png')}==expected
frames=root/'review-frames'
frames.mkdir()
report={'state':'RENDERED_TECHNICAL_REVIEW_ONLY','scope':scope,'visual_acceptance':False,'native_playback':False,'products':[]}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
for f in files:
    streams=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',f]))['streams']
    assert len(streams)==2
    v=next(s for s in streams if s['codec_type']=='video')
    a=next(s for s in streams if s['codec_type']=='audio')
    assert (v['width'],v['height'],v['codec_name'],a['codec_name'],float(v['duration']))==(1920,1080,'h264','aac',15)
    assert Fraction(v['avg_frame_rate'])==30 and Fraction(v['r_frame_rate'])==30
    assert abs(float(a['duration'])-15)<.01
    times=sorted(int(n) for n in sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','packet=pts','-of','csv=p=0',f]).splitlines())
    assert len(times)==450 and all(n*Fraction(v['time_base'])==Fraction(j,30) for j,n in enumerate(times))
    sp.run(['ffmpeg','-v','error','-xerror','-threads','2','-i',f,'-f','null','-'],check=True)
    poster=root/'posters'/(f.stem+'.png')
    with Image.open(poster) as im:assert im.size==(1920,1080)
    # Decode exact frame indices, not screenshots of source mockups.
    indices=[0,60,190,320,347,390,420,435,449]
    dest=frames/f.stem
    dest.mkdir()
    select='+'.join(f'eq(n\\,{n})' for n in indices)
    sp.run(['ffmpeg','-v','error','-xerror','-threads','2','-i',f,'-vf','select='+select,
            '-fps_mode','vfr','-frames:v',str(len(indices)),str(dest/'sample-%02d.png')],check=True)
    samples=sorted(dest.glob('sample-*.png'))
    assert len(samples)==len(indices)
    for p,n in zip(samples,indices):
        with Image.open(p) as im:assert im.size==(1920,1080)
        p.rename(dest/f'frame-{n:03d}.png')
    # The outer background regions must continue to change in the final hold.
    # This is a motion smoke test; it does not prove aesthetic/logo acceptance.
    with Image.open(dest/'frame-435.png') as before, Image.open(dest/'frame-449.png') as after:
        regions=[(0,200,600,860),(1320,200,1920,860)]
        assert any(ImageChops.difference(before.convert('RGB').crop(r),after.convert('RGB').crop(r)).getbbox() is not None for r in regions)
    report['products'].append({'name':f.stem,'sha256':sha(f),'poster_sha256':sha(poster),
        'frames':len(times),'fps':30,'duration_seconds':15,'decoded_review_frames':indices,
        'background_motion_smoke':True})
    print(f.name,'technical review checks OK',flush=True)
(root/'technical-review.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
paths=sorted(p for p in root.rglob('*') if p.is_file())
archive=P('Spectrum-R7-Branding-Review-'+scope+'.zip')
with zipfile.ZipFile(archive,'x',zipfile.ZIP_DEFLATED,compresslevel=1) as z:
    for f in paths:z.write(f,str(f.relative_to(root)))
    z.writestr('SHA256SUMS.txt',''.join(sha(f)+'  '+str(f.relative_to(root))+'\n' for f in paths))
with zipfile.ZipFile(archive) as z:assert z.testzip() is None

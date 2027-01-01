from pathlib import Path as P
import subprocess as sp,json,hashlib,zipfile,concurrent.futures
from fractions import Fraction
from PIL import Image
root=P('spectrum')
files=sorted(root.glob('*.mp4'))
assert {f.stem for f in files}=={'HELLENIKA','Literature','OPSIS','GearWin','Media-Suite','Crawler','Kombos','Chronikologio','ENFIA-Pro'}
def test(f):
 v,a=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',f]))['streams']
 assert (v['width'],v['height'],v['codec_name'],a['codec_name'],float(v['duration']))==(1920,1080,'h264','aac',15)
 assert abs(float(a['duration'])-15)<.01
 times=sorted(int(n) for n in sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','packet=pts','-of','csv=p=0',f]).splitlines())
 assert len(times)==450 and all(n*Fraction(v['time_base'])==Fraction(j,30) for j,n in enumerate(times))
 sp.run(['ffmpeg','-v','error','-xerror','-threads','2','-i',f,'-f','null','-'],check=True)
 assert Image.open(root/'posters'/(f.stem+'.png')).size==(1920,1080)
 print(f.name,'OK',flush=True)
with concurrent.futures.ThreadPoolExecutor(3) as pool:list(pool.map(test,files))
paths=files+sorted((root/'posters').glob('*.png'))
with zipfile.ZipFile('Spectrum-R7-Branding-Review.zip','w',1+7,1) as z:
 for f in paths:z.write(f,str(f.relative_to(root)))
 z.writestr('SHA256SUMS.txt',''.join(hashlib.sha256(f.read_bytes()).hexdigest()+'  '+str(f.relative_to(root))+'\n' for f in paths))
with zipfile.ZipFile('Spectrum-R7-Branding-Review.zip') as z:assert z.testzip()==None

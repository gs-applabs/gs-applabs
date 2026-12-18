"""Build real, silent educational videos and illustrations from pinned public captures.
No synthetic application UI, no private source, no live recording claims.
Outputs belong to the website build, not application releases.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps
import io, json, subprocess, tempfile, urllib.request, re

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'assets' / 'feature-demos'
DATA = json.loads((ROOT/'product-features.js').read_text(encoding='utf-8').split('=',1)[1].strip().rstrip(';'))
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
BOLD = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
W,H = 960,540
CACHE = {}
def font(size,bold=False): return ImageFont.truetype(BOLD if bold else FONT,size)
def wrap(draw,text,f,width):
    result=[]; line=''
    for word in text.split():
        trial=(line+' '+word).strip()
        if line and draw.textlength(trial,font=f)>width:
            result.append(line);line=word
        else: line=trial
    if line:result.append(line)
    return result
def block(draw,xy,text,f,fill,width,spacing=5):
    x,y=xy
    for line in wrap(draw,text,f,width):
        draw.text((x,y),line,font=f,fill=fill)
        y+=f.size+spacing
    return y
def load(app,p):
    assert app['repo'] in {'OpsisNewsCrawler','san-shmera','Opsis','GearWin','OpsisMediaSuite','Kombos','HELLENIKA','Pagkosmia-Logotechnia-App','EnfiaPro','Opsis.UI-public'}
    assert re.fullmatch('[a-f0-9]{40}',app['ref'])
    assert re.fullmatch(r'[A-Za-z0-9_/-]+\.webp',p) and '..' not in p
    prefix,_,rest=p.partition('/')
    override=app.get('captureOverrides',{}).get(prefix)
    ref=override['ref'] if override else app['ref']
    path=override['directory']+rest if override else 'docs/product-snapshots/'+p
    assert re.fullmatch('[a-f0-9]{40}',ref)
    assert path.startswith(('docs/product-snapshots/','docs/website-previews/')) and '..' not in path
    key=(app['repo'],ref,path)
    if key not in CACHE:
        url='https://raw.githubusercontent.com/gs-applabs/'+key[0]+'/'+key[1]+'/'+key[2]
        req=urllib.request.Request(url,headers={'User-Agent':'GS-App-Labs-feature-tours'})
        with urllib.request.urlopen(req,timeout=45) as response:
            payload=response.read(12*1024*1024+1)
        if len(payload)>12*1024*1024: raise ValueError('Capture too large: '+p)
        with Image.open(io.BytesIO(payload)) as image:
            if image.format!='WEBP':raise ValueError('Unexpected format: '+p)
            CACHE[key]=image.convert('RGB')
    return CACHE[key].copy()
def slide(slug,app,f,index,overview=False):
    accent={'crawler':'#61d9c9','chronikologio':'#f0ce7d','opsis':'#67e8f9','gearwin':'#93c5fd','media':'#c4b5fd','kombos':'#f9a8d4','hellenika':'#f0ce7d','world-literature':'#f0ce7d','enfia':'#86d8bc','opsis-ui':'#93c5fd'}[slug]
    im=Image.new('RGB',(W,H),'#101a2b')
    d=ImageDraw.Draw(im)
    d.rectangle((0,0,W,5),fill=accent)
    d.text((30,22),'GS APP LABS  /  '+app['name'],font=font(17,True),fill=accent)
    y=block(d,(30,54),f[2],font(30,True),'#f8fafc',900)
    block(d,(30,y+1),f[1],font(19),'#b2c2d6',900)
    if f[9] and not overview:
        image=ImageOps.contain(load(app,f[9][index%len(f[9])][0]),(570,305),Image.Resampling.LANCZOS)
        x=30+(570-image.width)//2; y=142+(305-image.height)//2
        d.rounded_rectangle((25,137,605,452),radius=12,fill='#1d3048')
        im.paste(image,(x,y))
        d.text((635,158),'0'+str(index+1)+' / 02',font=font(24,True),fill=accent)
        y=block(d,(635,198),f[6+2*index],font(23,True),'#f8fafc',290)
        block(d,(635,y+15),f[5+2*index],font(17),'#b2c2d6',290)
        note='Πραγματικό στιγμιότυπο · όχι καταγραφή χειρισμού / Real screenshot, not a live recording'
    else:
        for i in range(2):
            x=35+i*470
            active=(index==i or overview)
            d.rounded_rectangle((x,160,x+420,435),radius=18,fill='#1d3048',outline=accent if active else '#52657b',width=4 if active else 2)
            d.ellipse((x+22,184,x+78,240),fill=accent if active else '#52657b')
            d.text((x+50,212),str(i+1),font=font(25,True),fill='#101a2b',anchor='mm')
            y=block(d,(x+22,258),f[6+2*i],font(23,True),'#f8fafc',375)
            block(d,(x+22,y+12),f[5+2*i],font(18),'#c3d0df',375)
        d.text((480,297),'→',font=font(36,True),fill=accent,anchor='mm')
        note='Επεξηγηματικό διάγραμμα / Illustrative workflow — not the application UI'
    d.line((30,475,930,475),fill='#42536a',width=1)
    d.text((30,493),note,font=font(14),fill='#b2c2d6')
    if f[10:]:
        label='R4.1 / 1.5.0 development preview' if f[10]=='preview-r41' else 'R4 roadmap / development' if f[10]=='planned-r4' else 'Development documentation'
        d.text((930,520),label,font=font(12),fill=accent,anchor='rs')
    return im

def main():
    report=[]
    for slug,app in DATA.items():
        dest=OUT/slug;dest.mkdir(parents=True,exist_ok=True)
        for f in app['features']:
            ident=f[0];assert re.fullmatch('[a-z0-9-]+',ident)
            poster=dest/(ident+'.webp')
            slide(slug,app,f,0,overview=True).save(poster,format='WEBP',lossless=True,method=4)
            video=dest/(ident+'.webm')
            with tempfile.TemporaryDirectory() as td:
                p=Path(td)
                for i in range(2):slide(slug,app,f,i).save(p/f'frame{i}.png')
                # Two four-second instructional scenes, VP8/WebM for Chromium/Firefox.
                subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y',
                    '-loop','1','-framerate','12','-t','4','-i',str(p/'frame0.png'),
                    '-loop','1','-framerate','12','-t','4','-i',str(p/'frame1.png'),
                    '-filter_complex','[0:v][1:v]concat=n=2:v=1:a=0,format=yuv420p[v]',
                    '-map','[v]','-an','-c:v','libvpx','-deadline','good','-cpu-used','4',
                    '-threads','2','-crf','20','-b:v','500k','-r','12',str(video)],check=True)
            meta=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(video)],text=True))
            assert 7.9<=float(meta['format']['duration'])<=8.2
            assert meta['streams'][0]['codec_type']=='video' and len(meta['streams'])==1
            assert video.stat().st_size>1000
            # H.264 fallback for browsers without VP8/WebM decoding; same instructional frames.
            mp4=dest/(ident+'.mp4')
            subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-i',str(video),
                '-an','-c:v','libx264','-profile:v','baseline','-level','3.1','-preset','fast','-crf','21','-pix_fmt','yuv420p',
                '-movflags','+faststart','-threads','2',str(mp4)],check=True)
            alternative=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(mp4)],text=True))
            assert 7.9<=float(alternative['format']['duration'])<=8.2
            assert len(alternative['streams'])==1 and alternative['streams'][0]['codec_name']=='h264'
            assert 1000<mp4.stat().st_size<=5*1024*1024
            report.append({'product':slug,'feature':ident,'source_commit':app['ref'],'capture_sources':app.get('captureOverrides',{}),'stage':f[10] if len(f)>10 else False,'kind':'screenshot_sequence' if f[9] else 'illustrative_diagram','video':str(video.relative_to(ROOT)),'poster':str(poster.relative_to(ROOT)),'bytes':video.stat().st_size,'mp4':str(mp4.relative_to(ROOT)),'mp4_bytes':mp4.stat().st_size,'duration':float(meta['format']['duration'])})
            print('Built',slug,ident,video.stat().st_size,flush=True)
    assert len(report)==sum(len(a['features']) for a in DATA.values())
    (OUT/'manifest.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    print('PASS:',len(report),'validated instructional clips and explanatory WebP posters')
if __name__=='__main__':main()

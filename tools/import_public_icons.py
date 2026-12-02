import base64,hashlib,io,json,os,urllib.request,re
from pathlib import Path
from PIL import Image
specs=json.loads(Path('docs/PUBLIC-ICON-SOURCES.json').read_text())
p=Path('README.md')
s=p.read_text(encoding='utf-8')
for repo,slug,source,sha in specs:
    assert repo in {'Opsis','san-shmera','HELLENIKA','Pagkosmia-Logotechnia-App'}
    refs={'Opsis':'9f38bee94c7622d6812cd653336954f99f686b3c','san-shmera':'5ae6ff100e2f57171264a41b59fa4a37661ba312','HELLENIKA':'f19cf9be75544ef824c227d7be1b9fada7c95dbf','Pagkosmia-Logotechnia-App':'9b91f99076cc4d9107987da481618ce718212191'}
    url=f'https://raw.githubusercontent.com/gs-applabs/{repo}/{refs[repo]}/{source}'
    req=urllib.request.Request(url,headers={'Accept':'application/vnd.github+json','User-Agent':'GS-App-Labs-branding'})
    with urllib.request.urlopen(req,timeout=30) as f: raw=f.read()
    assert hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()==sha
    im=Image.open(io.BytesIO(raw))
    size=max(im.ico.sizes(),key=lambda x:x[0]*x[1])
    im=im.ico.getimage(size).convert('RGBA')
    out=Path(f'assets/projects/{slug}-official-icon.webp')
    im.save(out,lossless=True,exact=True,method=6)
    with Image.open(out) as check: assert check.convert('RGBA').tobytes()==im.tobytes()
    # Add an authentic icon alongside its card, keeping the existing banner and descriptive text.
    marker=f'<a href="https://github.com/gs-applabs/{repo}"><picture>'
    if str(out) not in s:
        if marker not in s: raise RuntimeError('Missing card: '+repo)
        s=s.replace(marker,f'<p><img src="{out.as_posix()}" width="32" height="32" alt="{slug} authentic application icon"/></p>\n'+marker,1)
p.write_text(s,encoding='utf-8')
print('Verified and converted four public ICO files.')

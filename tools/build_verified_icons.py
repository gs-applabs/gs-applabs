"""Materialize verified application icons for the public staging directory."""
import hashlib,io,re,urllib.request
from PIL import Image
SOURCES={
 'opsis':('Opsis','a4a4cd0723ffe85ad85aa1aa8f502e3dcc39ea22','tools/intro/icons/spectrum-glass-transparent.png','ff6275e2ebe9e30f9b575ef1d34d304c03a558cc','Glass Spectrum development artwork'),
 'hellenika':('HELLENIKA','48f3e5a15cef104e992446989f2fa8bdc3befa33','Hellenika.Desktop.Wpf/Resources/App15-preview.ico','6e9ae62e25909e871f9d79b9e5f57210f46878c2','Development 1.5 icon'),
 'world-literature':('Pagkosmia-Logotechnia-App','b04161a8f7a888ae236902f08ca05af0706064e1','PGK.Desktop.Wpf/Resources/App15-preview.ico','a8c0f6b61d61b8f941490fa7c00db294a429e8c8','Development 1.5 icon'),
 'enfia':('EnfiaPro','2e849b6e4e1beee5581c0ab3a902931c6d12532f','Assets/app.ico','a7b395feca416913646f34779cfb278a92c37add','Development application icon')
}
def build(root):
    output=set()
    for slug,(repo,ref,src,digest,label) in SOURCES.items():
        url=f'https://raw.githubusercontent.com/gs-applabs/{repo}/{ref}/{src}'
        request=urllib.request.Request(url,headers={'User-Agent':'GS-App-Labs-Website-Build'})
        with urllib.request.urlopen(request,timeout=30) as response:
            payload=response.read(2*1024*1024+1)
        assert len(payload)<=2*1024*1024
        assert hashlib.sha1(b'blob '+str(len(payload)).encode()+b'\0'+payload).hexdigest()==digest,slug
        name=f'assets/projects/{slug}-verified-r41.webp'
        path=root/name;path.parent.mkdir(parents=True,exist_ok=True)
        with Image.open(io.BytesIO(payload)) as ico:
            if src.endswith('.png'):
                assert slug=='opsis' and ico.format=='PNG'
                original=ico.convert('RGBA')
                assert original.getchannel('A').getextrema()[0]==0
            else:
                assert ico.format=='ICO'
                original=ico.ico.getimage(max(ico.ico.sizes(),key=lambda s:s[0]*s[1])).convert('RGBA')
            original.save(path,format='WEBP',lossless=True,method=6,exact=True)
            with Image.open(path) as check:assert check.size==original.size and check.convert('RGBA').tobytes()==original.tobytes()
        output.add(name)
        home=root/'index.html';html=home.read_text(encoding='utf-8')
        pattern=r'(<a class="orbit-tile" href="'+re.escape(slug)+r'/"[^>]*>)(.*?)(<span class="orbit-name">)'
        icon=f'<span class="orbit-icon"><img src="{name}" alt="" width="42" height="42" decoding="async" title="{label}"></span>'
        html,n=re.subn(pattern,lambda m:m[1]+icon+m[3],html,count=1,flags=re.S);assert n==1,slug
        pattern=r'(<article class="appcard"[^>]*data-app="'+re.escape(slug)+r'"[^>]*>.*?<h3 class="studio-product-name">)(?:<span class="studio-icon">.*?</span>)?'
        icon=f'<span class="studio-icon"><img src="{name}" width="40" height="40" alt="" loading="lazy" decoding="async" title="{label}"></span>'
        html,n=re.subn(pattern,lambda m:m[1]+icon,html,count=1,flags=re.S);assert n==1,slug
        home.write_text(html,encoding='utf-8')
        for page,prefix in [(slug+'/index.html','../'),(slug+'.html','')]:
            path=root/page;html=path.read_text(encoding='utf-8')
            icon=f'<img src="{prefix+name}" width="72" height="72" alt="" decoding="async" title="{label}" style="object-fit:contain;margin-bottom:12px">'
            if re.search(r'<img\b[^>]*class="product-banner"[^>]*>',html):
                html,n=re.subn(r'<img\b[^>]*class="product-banner"[^>]*>',icon,html,count=1)
            else:
                html,n=re.subn(r'<h1\b',lambda m:icon+m[0],html,count=1)
            assert n==1,page
            path.write_text(html,encoding='utf-8')
        print('PASS: verified icon',slug,digest)
    return output

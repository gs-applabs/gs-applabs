"""Create small, explicitly labeled screenshot slideshows and social preview artwork.
No synthetic product screenshots, no audio, no private repos. Public product allowlist.
"""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageOps
from io import BytesIO
import json, tempfile, subprocess, urllib.request, re
root=Path(__file__).resolve().parents[1]
apps=json.loads((root/"catalog.js").read_text().split("=",1)[1].strip().rstrip(";"))
allowed={"Opsis","GearWin","OpsisMediaSuite","OpsisNewsCrawler","Kombos","san-shmera"}
assert {a["repo"] for a in apps}==allowed
out=root/"assets/showcase";out.mkdir(parents=True,exist_ok=True)
font_path="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
bold_path="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def font(size,bold=False): return ImageFont.truetype(bold_path if bold else font_path,size)
def get(a,file):
    url=f'https://raw.githubusercontent.com/gs-applabs/{a["repo"]}/{a["branch"]}/docs/product-snapshots/{file}'
    with urllib.request.urlopen(urllib.request.Request(url,headers={"User-Agent":"GS-App-Labs-showcase"}),timeout=30) as f:
        image=Image.open(BytesIO(f.read())).convert("RGB")
    if image.width<100 or image.height<100:raise ValueError("Invalid screenshot: "+file)
    return image
def fitted(image,w,h):return ImageOps.contain(image,(w,h),Image.Resampling.LANCZOS)
def background(w,h):
    im=Image.new("RGB",(w,h));d=ImageDraw.Draw(im)
    for y in range(h):
        c=tuple(int(a+(b-a)*y/max(1,h-1)) for a,b in zip((10,18,33),(28,44,69)))
        d.line((0,y,w,y),fill=c)
    return im
def logo(d,x,y,size,accent):
    d.rounded_rectangle((x,y,x+size,y+size),radius=size//6,fill="#14233a",outline=accent,width=2)
    d.text((x+size/2,y+size*.43),"GS",font=font(int(size*.45),True),fill="white",anchor="mm")
    d.text((x+size/2,y+size*.76),"APP LABS",font=font(max(10,int(size*.12)),True),fill=accent,anchor="mm")
def wrap(d,text,f,maxwidth):
    lines=[];line=""
    for word in text.split():
        trial=(line+" "+word).strip()
        if line and d.textlength(trial,font=f)>maxwidth:lines.append(line);line=word
        else:line=trial
    if line:lines.append(line)
    return lines
def frame(a,im,number,total):
    canvas=background(1280,720);d=ImageDraw.Draw(canvas);color=a["color"]
    d.rectangle((0,0,1280,5),fill=color);logo(d,27,19,65,color)
    d.text((110,27),a["name"],font=font(29,True),fill="#f8fafc")
    d.text((110,63),"GS APP LABS  /  APPLICATION SCREENSHOT TOUR",font=font(13),fill="#abc0d8")
    shot=fitted(im,1160,540);x=(1280-shot.width)//2;y=100+(540-shot.height)//2
    d.rounded_rectangle((x-5,y-5,x+shot.width+5,y+shot.height+5),radius=8,fill="#30435d")
    canvas.paste(shot,(x,y))
    d.text((38,672),"Windows CI screenshot • demonstration data may appear",font=font(16),fill="#abc0d8")
    d.text((1240,672),f"{number:02d} / {total:02d}",font=font(17,True),fill=color,anchor="ra")
    return canvas
def social(a,im):
    c=background(1280,640);d=ImageDraw.Draw(c);accent=a["color"];logo(d,48,42,90,accent)
    d.text((155,53),"GS APP LABS",font=font(22,True),fill=accent)
    d.text((155,86),"INDEPENDENT SOFTWARE STUDIO",font=font(14),fill="#a9bbd2")
    y=175
    for line in wrap(d,a["name"],font(44,True),505):
        d.text((48,y),line,font=font(44,True),fill="#f8fafc");y+=57
    y+=18
    for line in wrap(d,a["en"][0],font(25),490):
        d.text((48,y),line,font=font(25),fill="#c2d4e8");y+=35
    d.rounded_rectangle((48,510,338,565),radius=10,fill=accent)
    d.text((193,537),"Explore on GitHub",font=font(19,True),fill="#102033",anchor="mm")
    shot=fitted(im,665,465);x=580+(665-shot.width)//2;y=130+(465-shot.height)//2
    d.rounded_rectangle((x-6,y-6,x+shot.width+6,y+shot.height+6),radius=9,fill="#40536d")
    c.paste(shot,(x,y));d.text((48,602),"github.com/gs-applabs/"+a["repo"],font=font(16),fill="#a9bbd2")
    return c
for a in apps:
    imgs=[get(a,f) for f in a["shots"][:6]]
    frames=[frame(a,im,i+1,len(imgs)) for i,im in enumerate(imgs)]
    slug=a["id"];social(a,imgs[0]).save(out/(slug+"-social.webp"),format="WEBP",lossless=True,method=6,exact=True)
    # GIF is a compact preview, MP4 is a 30-second silent screenshot tour.
    gif=[f.resize((640,360),Image.Resampling.LANCZOS).convert("P",palette=Image.Palette.ADAPTIVE,colors=96) for f in frames]
    gif[0].save(out/(slug+".gif"),save_all=True,append_images=gif[1:],duration=1800,loop=0,optimize=True)
    with tempfile.TemporaryDirectory() as td:
        td=Path(td);listing=[]
        for i,im in enumerate(frames):
            path=td/f"frame{i:02d}.png";im.save(path);listing.extend([f"file '{path}'",f"duration {30/len(frames):.6f}"])
        listing.append(f"file '{path}'")
        concat=td/"concat.txt";concat.write_text("\n".join(listing))
        subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",str(concat),"-t","30","-vf","fps=24,format=yuv420p","-c:v","libx264","-preset","fast","-crf","23","-movflags","+faststart","-an",str(out/(slug+".mp4"))],check=True)
    for suffix in ("-social.webp",".gif",".mp4"):
        if (out/(slug+suffix)).stat().st_size<1000:raise ValueError("Invalid output "+slug+suffix)
    print("Created:",slug)
# Brand preview uses the same genuine screenshots, not new fictional application mockups.
brand=background(1280,640);d=ImageDraw.Draw(brand);logo(d,38,35,102,"#67e8f9")
d.text((164,46),"GS App Labs",font=font(49,True),fill="#f8fafc")
d.text((166,106),"Independent Windows software • Designed & developed in Greece",font=font(19),fill="#b8c9dd")
for i,a in enumerate(apps):
    im=fitted(get(a,a["shots"][0]),390,196);x=31+(i%3)*416;y=165+(i//3)*229
    d.rounded_rectangle((x,y,x+386,y+205),radius=8,fill="#122136",outline="#3b506b",width=1)
    brand.paste(im,(x+(386-im.width)//2,y+(178-im.height)//2))
    d.rectangle((x,y+178,x+386,y+205),fill="#16263b")
    d.text((x+10,y+182),a["name"],font=font(13,True),fill=a["color"])
brand.save(out/"gs-applabs-social.webp",format="WEBP",lossless=True,method=6,exact=True)
# Make an optional animated studio showcase, distinct from the existing static accessible banner.
slides=[]
for a in apps:
    im=social(a,get(a,a["shots"][0])).resize((800,400),Image.Resampling.LANCZOS)
    slides.append(im.convert("P",palette=Image.Palette.ADAPTIVE,colors=96))
slides[0].save(out/"gs-applabs.gif",save_all=True,append_images=slides[1:],duration=1900,loop=0,optimize=True)
# Keep animated media user-controlled on the website; no autoplay or trackers.
page=root/"showcase.html";s=page.read_text(encoding="utf-8")
for a in apps:
    slug=a["id"];marker=f'<section class="section" id="{slug}">'
    start=s.index(marker);end=s.index("</section>",start)
    item=f'<div class="media-tour"><video controls preload="none" poster="assets/showcase/{slug}-social.webp" width="1280" height="720"><source src="assets/showcase/{slug}.mp4" type="video/mp4"></video><p class="fine">30-second silent screenshot slideshow / Παρουσίαση στιγμιοτύπων 30 δευτερολέπτων, χωρίς ήχο.</p><p><a href="assets/showcase/{slug}.gif">Animated GIF</a> · <a href="assets/showcase/{slug}-social.webp">Social preview WebP</a></p></div>'
    if f'assets/showcase/{slug}.mp4' not in s[start:end]:s=s[:end]+item+s[end:]
page.write_text(s,encoding="utf-8")
for a in apps:
    page=root/(a["id"]+".html");s=page.read_text(encoding="utf-8")
    url=f'https://raw.githubusercontent.com/gs-applabs/gs-applabs/main/assets/showcase/{a["id"]}-social.webp'
    s=re.sub(r'(<meta property="og:image" content=")[^"]+(")',lambda m:m[1]+url+m[2],s)
    page.write_text(s,encoding="utf-8")
page=root/"index.html";s=page.read_text(encoding="utf-8")
s=re.sub(r'(<meta property="og:image" content=")[^"]+(")',lambda m:m[1]+"https://raw.githubusercontent.com/gs-applabs/gs-applabs/main/assets/showcase/gs-applabs-social.webp"+m[2],s)
page.write_text(s,encoding="utf-8")
print("Created 6 GIFs, 6 silent MP4 tours, 7 social previews and animated studio gallery.")

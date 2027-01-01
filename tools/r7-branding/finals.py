from identity import logo,corporate
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from math import *
import subprocess as sp,glob,random
random.seed(5)
src=glob.glob('audio/OPSIS/*webm')[0]
def ease(x):
 x=min(1,max(0,x));return x*x*(3-2*x)
def gear(r,n,c):
 s=r*3;im=Image.new('RGBA',(s*2,s*2));d=ImageDraw.Draw(im)
 def pt(j,b):return s+b*s*cos(j*tau/n),s+b*s*sin(j*tau/n)
 d.polygon([pt(j+a,b) for j in range(n) for a,b in [(0,.81),(.14,.81),(.26,.996),(.67,.996),(.79,.81)]],fill=c)
 for a,f in [(.53,(0,0,0,0)),(.37,c),(.21,(0,0,0,0))]:
  b=s*a;d.ellipse((s-b,s-b,s+b,s+b),fill=f)
 return im.resize((2*r,2*r),1)
gears=[(gear(104,14,'#53bfff'),111,192,1),(gear(74,10,'#ecf9ff'),227,80,-1.4),(gear(59,8,'#948fff'),252,230,-1.75)]
def mark(t):
 a=Image.new('RGBA',(320,300))
 for b,x,y,v in gears:a.alpha_composite(b.rotate(v*t*29,resample=3),(x-b.width//2,y-b.height//2))
 return a
def txt(s,n,c='white',w='Semibold'):
 a=Image.new('RGBA',(1920,200));ImageDraw.Draw(a).text((960,98),s,font=ImageFont.truetype('/usr/share/fonts/truetype/open-sans/OpenSans-'+w+'.ttf',n),anchor='mm',fill=c);return a.crop(a.getbbox())
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,subprocess as sp,random,sys,wave,glob
from math import *
apps=[
('HELLENIKA','Ελληνική Γραμματεία','Αρχαία κείμενα, μετάφραση και ερμηνεία','ffca70','hellenika'),
('Literature','Παγκόσμια Λογοτεχνία','Κλασικά έργα από όλο τον κόσμο','f8c582','world-literature'),
('OPSIS','OPSIS','Spectrum','44dcff','opsis'),
('GearWin','GearWin','Φροντίδα και βελτιστοποίηση του υπολογιστή','73baff','gearwin'),
('Media-Suite','OPSIS Media Suite','Αναπαραγωγή και επεξεργασία πολυμέσων','46bcff','media'),
('Crawler','OPSIS News Crawler','Ειδήσεις, αγορές και καιρός σε μία ροή','52e7d6','crawler'),
('Kombos','Κόμβος','Εργαλεία και βοηθοί τεχνητής νοημοσύνης','ff98bd','kombos'),
('Chronikologio','Χρονικολόγιο','Ημερολόγιο, επέτειοι και αστρονομικά φαινόμενα','9cbfff','chronikologio'),
('ENFIA-Pro','ΕΝΦΙΑ Pro','Ακίνητα και υπολογισμός ΕΝΦΙΑ','69e2c6','home'),
('EnterSoftOne','EnterSoftOne Scheduled Importer','Προγραμματισμένη εισαγωγή από Excel στο ERP  •  Έκδοση 60','88e4ae','erp')]
i=int(sys.argv[1])
if not 0<=i<9:raise SystemExit('Review renderer: EnterSoftOne needs a verified original icon')
name,title,sub,h,key=apps[i];C=tuple(bytes.fromhex(h));random.seed(24+i)
def font(n,b='Semibold'):return ImageFont.truetype('/usr/share/fonts/truetype/open-sans/OpenSans-'+b+'.ttf',n)
def text(s,f,c):
 a=Image.new('RGBA',(1920,180));ImageDraw.Draw(a).text((960,90),s,font=f,anchor='mm',fill=c);return a.crop(a.getbbox())
ser=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf',91)
T=text(title,ser if i<2 else font(65 if i==9 else 106), '#fffaf2')
S=text(sub,font(40,'Regular'),C);F=text('Ένα οικοσύστημα, αμέτρητες δυνατότητες',font(43,'Regular'),'#ecf3ff')
brand=corporate()
icon=logo(key)
icon.thumbnail((390,390),Image.Resampling.LANCZOS)
y,x=np.mgrid[:540,:960];r=((x-480)/335)**2+((y-195)/215)**2
base=np.array([19,5,16] if i==1 else [4,10,23]);glow=np.array([99,21,36] if i==1 else [51,34,11] if i==0 else np.array(C)*.24)
bg=Image.fromarray(np.uint8(base+np.exp(-r[:,:,None])*glow+np.random.default_rng(42).random((540,960,1))*2)).resize((1920,1080))
stars=[(random.randrange(1920),random.randrange(1080),random.random()*6,random.choice([1,1,2,3])) for _ in range(165)]
def ease(x):
 x=min(1,max(0,x));return x*x*(3-2*x)
def put(a,x,y,w,o):
 if o<=0 or w<2:return
 b=a.resize((int(w),int(w*a.height/a.width)),3) if w!=a.width else a
 m=b.getchannel('A');im.paste(b,(round(x-b.width/2),round(y-b.height/2)),m if o>=1 else m.point(lambda p:p*o))
def line(p,a=100,w=3):d.line(p,C+(int(a*op),),w,joint='curve')
def ring(x,y,r,a=90,w=2,ratio=1):d.ellipse((x-r,y-r*ratio,x+r,y+r*ratio),outline=C+(int(a*op),),width=w)
def polar(x,y,r,u):return x+r*cos(u),y+r*sin(u)
old=Image.open('transition.png')
import shutil
p=sp.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s 1920x1080 -r 30 -i - -i {src} -map 0:v -map 1:a -af aresample=48000:async=1:first_pts=0,apad,atrim=end_sample=720000 -c:v libx264 -preset veryfast -threads 3 -crf 15 -pix_fmt yuv420p -c:a aac -b:a 224k -movflags +faststart spectrum/{name}.mp4'.split(),stdin=sp.PIPE)
with open('common.rgb','rb') as cache:shutil.copyfileobj(cache,p.stdin,1048576)
for frame in range(348,450):
 t=11.6+min(frame-348,72)/30;op=ease((t-11.6)/.83)
 im=Image.blend(old,bg,op);d=ImageDraw.Draw(im,'RGBA')
 for x,y,q,b in stars:
  x=(x+17*t*sin(q))%1920;y=(y-9*t*(1+b))%1080
  if y>=900 and 700<=x<=1220:continue
  d.ellipse((x,y,x+b,y+b),C+(int(op*(75+60*sin(q+t*1.8))),))
 for side in (-1,1):
  X=960+side*(600+70*(1-op));Y=502+18*sin(t*.7)
  if i==0:
   for j in range(3):
    x=X+side*144*j;y=300-j*65+34*sin(t+j)
    for k in range(7):line([(x-37+k*12,y),(x-37+k*12,854)],80-15*j,4)
    for k in range(3):line([(x-60+k*7,y-28+k*11),(x+60-k*7,y-28+k*11)],140,5)
    line([(x-60,862),(x+60,862)],120,7)
  if i in (0,1):
   for j in range(14):
    u=t*.75+j*.11;w=(350+75*sin(u))*op;y=850 if not i else 555
    line([(X+side*w*k/80,y+j*7-100*sin(pi*k/130+u*.2)*k/80-40*sin(pi*k/80)) for k in range(81)],90+j*6,2)
  if i==2:
   for j in range(19):line([(X+side*k,500+sin(k*.009+t+j*.09)*130+sin(t+k*.015)*50+j*6) for k in range(-390,430,4)],105,3)
  if i==3:
   for x,y,r,s in [(X,Y,187,1),(X+side*235,Y+212,117,-1.6)]:
    line([polar(x,y,r*(1 if k%4 in (1,2) else .85),k*tau/64+t*.28*s) for k in range(65)],150,6);ring(x,y,r*.61,105,6);ring(x,y,r*.26,150,9)
  if i==4:
   for j in range(40):
    x=X+side*(j-15)*13;b=15+abs(sin(t*3+j*.18)*sin(j*.32+t))*140;line([(x,Y-b),(x,Y+b)],130,6)
  if i==5:
   ring(X,Y,184,185)
   for j in range(8):
    a=cos(t*.39+j*pi/8);line([(X+183*a*cos(k*.04),Y+183*sin(k*.04)) for k in range(159)],120,2)
   for j in range(-3,4):
    b=sqrt(184**2-(j*44)**2);line([(X-b,Y+j*44),(X+b,Y+j*44)],105,2)
    x=X+((t*160+j*91)%690)-345;line([(x,Y+j*44),(x+57,Y+j*44)],240,5)
  if i==6:
   pts=[polar(X,Y,145+104*sin(j*13+t*.61),j*2.4+t*.12) for j in range(25)]
   for j,a in enumerate(pts):
    for b in pts[:j]:
     if dist(a,b)<152:line([a,b],135,2)
    ring(*a,7,245,6)
  if i==7:
   ring(X,Y,190,130)
   for j in range(60):line([polar(X,Y,r,j*tau/60) for r in (185,161 if j%5==0 else 175)],180)
   for k in (1,2):line([(X,Y),polar(X,Y,k*72,t*k**3*.13)],230,7)
   d.text((X,Y+80),('16' if t<12.83 else '17'),font=font(42),anchor='mm',fill=C+(int(op*180),))
  if i==8:
   for j in range(5):
    x=X+j*side*15;y=Y+25*sin(t+j*.45);line([(x-158*op,y),(x,y-144),(x+158*op,y),(x+158*op,y+141),(x-158*op,y+141),(x-158*op,y)],160-j*27,4)
  if i==9:
   for j in range(6):
    for k in range(4):
     x=X-180+95*k;y=Y-120+48*j;line([(x,y),(x+82,y),(x+82,y+36),(x,y+36),(x,y)],80,2);line([(x+7,y+18),(x+66,y+18)],90+80*sin(t*4-j-k),5)
 for j in range(3):
  r=202+j*18+6*sin(t+j);a=t*(22+j*11)+120*j;d.arc((960-r,385-r,960+r,385+r),a,a+122,C+(int(op*162),),3)
 if i==9:
  for side in (-1,1):
   x=960+side*590
   for j in range(7):
    px=x-180+360*((t*1.2+j*.05)%1)
    d.ellipse((px,341,px+9,350),C+(int(225*op),))
   if t>13.3:line([(x-26,274),(x-7,293),(x+31,251)],220,7)
 put(icon,960,385,op*(345 if i==2 else 290)+5*op*sin(t*5),op)
 for j,l in enumerate([T,S,brand]):
  m=ease((t-11.93-j*.24)/.78);put(l,960,[692,821,977][j]+39*(1-m),420 if j==2 else l.width,m)
 if frame==449:im.save('spectrum/posters/'+name+'.png')
 p.stdin.write(im.tobytes())
p.stdin.close();assert p.wait()==0

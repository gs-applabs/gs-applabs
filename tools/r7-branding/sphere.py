from identity import logo, corporate
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from math import *
import subprocess as sp,glob,random
import numpy as np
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
def put(a,x,y,w,o):
 if o<=0 or w<2:return
 b=a.resize((int(w),int(w*a.height/a.width)),3) if w!=a.width else a
 m=b.getchannel('A');im.paste(b,(round(x-b.width/2),round(y-b.height/2)),m if o>=1 else m.point(lambda p:p*o))
names=['GearWin','OPSIS Media Suite','Χρονικολόγιο','Κόμβος','HELLENIKA','News Crawler','Παγκόσμια Λογοτεχνία','ENFIA Pro']
icons=[]
for k in ['gearwin','media','chronikologio','kombos','hellenika','crawler','world-literature','home']:
 a=logo(k)
 a.thumbnail((180,180));icons.append(a.convert('RGBA'))
labels=[txt(n,26) for n in names]
slogan=txt('Ένα οικοσύστημα, αμέτρητες δυνατότητες',64)
title=txt('GearWin',120);sub=txt('Φροντίδα και βελτιστοποίηση του υπολογιστή',39,'#b7dfff','Regular')
brand=corporate()
# Use the actual Spectrum artwork in the opening, not an unverified crop of the old clip.
y,x=np.mgrid[:540,:960]
r=((x-480)/335)**2+((y-270)/215)**2
blank=Image.fromarray(np.uint8(np.array([4,10,23])+np.exp(-r[:,:,None])*np.array([10,35,60]))).resize((1920,1080),3)
orb=logo('opsis')
orb.thumbnail((566,566),Image.Resampling.LANCZOS)
im=blank.copy()
put(orb,960,537,566,1)
bg=im.copy()
p=open('common.rgb','wb')
stars=[(random.randrange(1920),random.randrange(1080),random.random()*6) for _ in range(330)]
for f in range(348):
 t=f/30
 im=blank.copy()
 if f<70:
  put(orb,960,537,566,ease(t/.7))
 if f>=70:
  b=ease((t-8)/1.9);o=ease((t-2.33)/.6)
  put(orb,960,537,566*(1-b)+9*sin((t-2.33)*2),1-b)
  if o<1:im=Image.blend(bg,im,o)
  d=ImageDraw.Draw(im,'RGBA')
  for x,y,q in stars:
   x=(x+sin(q)*t*11)%1920;y=(y-8*t)%1080
   if t>=9.9 and 720<=x<=1200 and 350<=y<=520:continue
   d.ellipse((x,y,x+2,y+2),(165,216,255,int(o*(85+71*sin(t*2+q)))))
  for j in range(3):
   w=(690+j*35)*(1-b);h=(353+j*24)*(1-b)
   if w>1:
    d.ellipse((960-w,540-h,960+w,540+h),outline=(116,170,255,int(o*(1-b)*64)),width=2)
    for k in range(4):
     u=t*30+j*120-k*5;d.arc((960-w,540-h,960+w,540+h),u-6,u,(120,211,255,int(o*(1-b)*(200-45*k))),3)
  for j,a in enumerate(icons):
   z=ease((t-2.34-j*.18)/1.07);u=-pi/2+j*tau/len(icons)-1.6*(1-z)+.36*(t-5)+b*2
   depth=1+.13*sin(u)
   x=960+737*cos(u)*z*(1-b);y=508+356*sin(u)*z*(1-b)
   pulse=(t*.77+j*.27)%1
   alpha=int(92*z*(1-b))
   d.line([(960,537),(x,y)],(113,181,255,alpha//2),2)
   for k in range(10):
    v=max(0,pulse-k*.009)
    px=960+(x-960)*v;py=537+(y-537)*v
    d.ellipse((px-3,py-3,px+3,py+3),(159,224,255,alpha*2-k*alpha//5))
   put(a,x,y,(121 if j==0 else 90)*z*(1-b)*depth,z*(1-b))
   l=labels[j];put(l,x,y+72*depth,l.width,ease((t-4-j*.1)/.55)*(1-ease((t-8)/.36)))
  v=ease((t-9.9)/.5)*(1-ease((t-11.35)/.6))
  put(brand,960,435,420,v);put(slogan,960,552+36*(1-v),slogan.width,v)
 if f<60:
  d=ImageDraw.Draw(im,'RGBA')
  for x,y,q in stars:
   v=1-ease((t-.05*q)/1.6)
   X=960+(x-960)*v;Y=540+(y-540)*v
   d.ellipse((X,Y,X+3,Y+3),(169,215,255,int(190*v*ease(t/.45))))
 if f==190:im.save('orbit.jpg',quality=95)
 if f==347:im.save('transition.png');orb.save('sphere.png')
 p.write(im.tobytes())
p.close()

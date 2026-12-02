"""Select the profile banner for Athens calendar dates, without touching application code."""
from datetime import date,timedelta,datetime
from zoneinfo import ZoneInfo
from pathlib import Path
import re
def easter(y):
    # Julian computus, Gregorian conversion valid 1900–2099.
    if not 1900<=y<=2099: raise ValueError("Outside supported calendar range")
    a,b,c=y%4,y%7,y%19
    d=(19*c+15)%30
    e=(2*a+4*b-d+34)%7
    n=d+e+114
    return date(y,n//31,n%31+1)+timedelta(days=13)
def season(today):
    if (today.month==12) or (today.month==1 and today.day<=6):return 'christmas'
    if abs((today-easter(today.year)).days)<=7:return 'easter'
    if today.month in (6,7,8):return 'summer'
    return 'standard'
assert easter(2026)==date(2026,4,12)
assert season(date(2026,12,2))=='christmas'
assert season(date(2026,2,2))=='standard'
today=datetime.now(ZoneInfo('Europe/Athens')).date()
selected=season(today)
base='assets/banner' if selected=='standard' else 'assets/seasonal/'+selected
p=Path('README.md')
s=p.read_text(encoding='utf-8')
head,sep,rest=s.partition('\n')
if not sep or '<picture>' not in head:raise RuntimeError('Expected first-line adaptive banner')
for mode in ('light','dark'):
    assert Path(base+'-'+mode+'.svg').is_file()
    head,n=re.subn(r'assets/(?:banner|seasonal/(?:christmas|easter|summer))-'+mode+r'\.svg',base+'-'+mode+'.svg',head)
    if n==0:raise RuntimeError('Missing '+mode+' banner')
p.write_text(head+sep+rest,encoding='utf-8')
print(selected,today)

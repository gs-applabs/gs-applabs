#!/usr/bin/env python3
"""Import exact recovered R7 assets into a detached Git commit. Never moves refs."""
import argparse, hashlib, os, re, subprocess, tempfile, zipfile
from pathlib import Path
ZIP_SHA = '31c3439cf6040eadb147818cd1600f61294ccc3db6f9ec366f18e3919b5fbd99'
APPS = {'GearWin':'GearWin','OPSIS':'Opsis','Media-Suite':'OpsisMediaSuite',
        'Crawler':'OpsisNewsCrawler','HELLENIKA':'HELLENIKA','Literature':'Pagkosmia-Logotechnia-App',
        'Kombos':'Kombos','Chronikologio':'san-shmera','ENFIA-Pro':'EnfiaPro','EnterSoftOne':None}
GEAR_OLD='982a11f4764321173e97d0e78ecb9ec6da309ceeb545d004786555e034f798f6'
GEAR_ICON='ef2148e2e4e1210d0e6edaf7ca17429a389a98e6'
def req(c,m):
    if not c: raise ValueError(m)
def sha(b): return hashlib.sha256(b).hexdigest()
def git(*args,data=None,env=None):
    return subprocess.check_output(['git',*args],input=data,env=env)
def read_zip(path):
    raw=Path(path).read_bytes();req(sha(raw)==ZIP_SHA,'R7 ZIP SHA-256 mismatch')
    expected={n for a in APPS for n in (a+'.mp4','posters/'+a+'.png')}
    with zipfile.ZipFile(path) as z:
        req(len(z.namelist())==21 and set(z.namelist())==expected|{'SHA256SUMS.txt'},'unexpected ZIP layout')
        lines=z.read('SHA256SUMS.txt').decode().splitlines(); pins=dict((n,h) for h,n in (l.split('  ',1) for l in lines))
        req(len(lines)==20 and set(pins)==expected,'invalid member manifest')
        assets={n:z.read(n) for n in expected}
        req(all(sha(b)==pins[n] for n,b in assets.items()),'member SHA-256 mismatch')
    return raw, assets, pins
def current(head,path): return git('show',head+':'+path)
def absent(head,path): return not git('ls-tree',head,'--',path).strip()
def check_repo(repo):
    remote=git('remote','get-url','origin').decode().strip().removesuffix('.git')
    req(remote.lower() in {f'https://github.com/gs-applabs/{repo}'.lower(),f'git@github.com:gs-applabs/{repo}'.lower(),f'ssh://git@github.com/gs-applabs/{repo}'.lower()},'unexpected origin repository')
def replace_pin(b,old,new,path):
    matches=list(re.finditer(re.escape(old.encode()),b,re.I))
    req(len(matches)==1,'unexpected pin count: '+path)
    m=matches[0];return b[:m.start()]+(new.upper() if m.group().isupper() else new).encode()+b[m.end():]
def changes_for(head,mode,app,raw,assets,pins):
    if mode=='archive':
        check_repo('gs-applabs'); root='assets/intro-r7/'
        changes={root+'Spectrum-R7-Recovered.zip':raw,root+'SHA256SUMS.txt':''.join(f'{pins[n]}  {n}\n' for n in sorted(pins)).encode()}
    elif mode=='stage':
        req(app in APPS and APPS[app], 'no authorized app repository');check_repo(APPS[app]);root='docs/recovery/r7/'
        changes={root+app+'.mp4':assets[app+'.mp4'],root+'poster.png':assets['posters/'+app+'.png'],root+'SHA256SUMS.txt':f"{pins[app+'.mp4']}  {app}.mp4\n{pins['posters/'+app+'.png']}  poster.png\n".encode()}
    else:
        req(app=='GearWin','only GearWin has a supported active-candidate adapter; use stage for other apps');check_repo('GearWin')
        root='wpf/OptimizerWpf/';video=root+'Assets/intro/intro.mp4';poster=root+'Assets/intro/poster-clean.png'
        req(git('rev-parse',head+':'+root+'AppIcon.ico').decode().strip()==GEAR_ICON,'GearWin icon changed')
        req(sha(current(head,video))==GEAR_OLD,'GearWin old video mismatch')
        req(git('rev-parse',head+':'+poster).decode().strip()=='d42d9b2293974da270737c4581f8adb6690601aa','GearWin old poster mismatch')
        new=pins['GearWin.mp4'];changes={video:assets['GearWin.mp4'],poster:assets['posters/GearWin.png']}
        for path in (root+'IntroWindow.cs',root+'OptimizerWpf.csproj'):
            changes[path]=replace_pin(current(head,path),GEAR_OLD,new,path)
        path=root+'Assets/intro/README.txt';old=current(head,path)
        req(GEAR_OLD.encode() in old,'GearWin README changed')
        changes[path]=(f'GearWin / GS App Labs — Spectrum R7 Recovered candidate (2026-12-17).\nRecovered reconstruction, not proven byte-identical to original R7.\n1920x1080, H.264/AAC, 30 fps, 450 frames, 15 seconds.\nVideo SHA-256: {new}\nPoster SHA-256: {pins["posters/GearWin.png"]}\nWPF decoder, fallback, skip and installer policy unchanged.\nShared ecosystem lineup/logo review and native playback certification remain pending.\n').encode()
        found=git('grep','-i','-l',GEAR_OLD,head,'--','wpf').decode().splitlines()
        req(all(s.split(':',1)[1] in changes for s in found),'additional active GearWin pins must be reviewed')
        return changes
    for p,b in changes.items():
        if not absent(head,p): req(current(head,p)==b,'existing path differs: '+p)
    return changes
def commit(head,changes):
    with tempfile.TemporaryDirectory(prefix='r7-index-') as tmp:
        env=dict(os.environ,GIT_INDEX_FILE=str(Path(tmp)/'index'))
        git('read-tree',head,env=env)
        for path,data in sorted(changes.items()):
            blob=git('hash-object','-w','--stdin',data=data,env=env).decode().strip()
            git('update-index','--add','--cacheinfo','100644,'+blob+','+path,env=env)
        tree=git('write-tree',env=env).decode().strip()
        req(git('rev-parse','HEAD').decode().strip()==head,'HEAD advanced; retry')
        req(tree!=git('rev-parse',head+'^{tree}').decode().strip(),'already imported')
        return git('commit-tree',tree,'-p',head,'-m','R4.1: admit exact recovered Spectrum R7 assets (review candidate)',env=env).decode().strip()
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('zip');p.add_argument('--mode',choices=['verify','archive','stage','candidate'],default='verify');p.add_argument('--app',choices=APPS);p.add_argument('--create-commit',action='store_true');a=p.parse_args()
    raw,assets,pins=read_zip(a.zip);print('ZIP and 20/20 members: PASS')
    if a.mode=='verify': return
    head=git('rev-parse','HEAD').decode().strip();changes=changes_for(head,a.mode,a.app,raw,assets,pins)
    print('Base:',head);print('Paths:',*sorted(changes),sep='\n')
    if a.create_commit: print('Detached commit:',commit(head,changes))
    print('No branch or working tree changed. Review before promotion.')
if __name__=='__main__': main()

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
CENTRAL_REF='df6ce0d2744a4029f0b09a68c515217c1aa2a6f1'
CENTRAL_URL='https://github.com/gs-applabs/gs-applabs.git'
CENTRAL_PINS={
    "Chronikologio.mp4": "f19e9c226e124e3ec4167e2a481e0c53b6856311a15c53f26cf53e1ac4d8b28b",
    "Crawler.mp4": "c005b024a5dd52fbc89a6676790e9f5fb910a6dfde9fe838cf709634a57b458e",
    "ENFIA-Pro.mp4": "0da9f12b9ceca4c7ca5287c5b5062cf0baa8f20d83d3ed457ad4c1143919ce09",
    "EnterSoftOne.mp4": "b14718bd60ee027f3ee8b349b3aa1d82a3f9bdfd2c9f97ec49d976111378cfa1",
    "GearWin.mp4": "69d2fc00fa5794bf4ad0d57a01174bae9d96848b14b22786f2062fcfa62b5838",
    "HELLENIKA.mp4": "194e390e7e9bd7ac60cc2015e5a60738789eb4bb61aa7d2d008b496e77c7e49b",
    "Kombos.mp4": "b3d2f94a1b55b5abb8368f569e470a150dc93c571fa971c6d468e315904f24d4",
    "Literature.mp4": "30261d3d88076f42dcb64f5696db35eeab306af1e4fb2e64a806a2d2c9b37ab3",
    "Media-Suite.mp4": "cb0377c56cab8c0bf358e11e8b6994d701203d6ad0deefc3b80ebeaf2e0465a2",
    "OPSIS.mp4": "48ad9fc604d5ce1486cd54d70357157d39c07b80219fef786b4cd88281daeb68",
    "posters/Chronikologio.png": "46dff187a65c68b74b51716b87a5c03008e2315ab3d26ad3b974c55c8cab6bdc",
    "posters/Crawler.png": "d1cafcca5f33d03c860a753933e1221e4dabf6c44b1e6ecf8a02e06a33f175b3",
    "posters/ENFIA-Pro.png": "2ae094ce1506508b136d6313558b226a047c8e3c794cad42ac839dc8d77d4e3a",
    "posters/EnterSoftOne.png": "d21b774ab19533d8aed3ce41a37c177d8c0f1961ce710f5fb1da5e61499c7506",
    "posters/GearWin.png": "b4f9880a3c41ef1cda579285cc759ae88f01239c4e6fe8ba43b82904b8e92d1b",
    "posters/HELLENIKA.png": "dcb8416a4ca6dc221c91ff85d74e25728d097cd01bb798bf9689a45d704a9e1a",
    "posters/Kombos.png": "36843cd7bd5f52a2965865195b4f3875674cd4912cda80d42c98d10723747bfc",
    "posters/Literature.png": "fecd1bcb42b1970651f38086856e59a30faaf3e68e54337fcd9389ae40e4ae5c",
    "posters/Media-Suite.png": "4de731a43ab9df8779f7d43809ef2e41e3ce1462315ecfebfed62ce8eedcf7af",
    "posters/OPSIS.png": "69ad0f69608c5ac27ead06bab11cbf6505489fb4bcf45f593338e6ef96c83457"
}
MEDIA_OLD='248b4d5c282f57f25a47b768d4fe4edf62be6f22d2fc99f20a5dfbf690089e20'
MEDIA_ICON='fc93d91e2a35d9290019461106875e1c95c50215'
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
def read_central(app=None):
    # Fetch only into the local object database, not into a branch or FETCH_HEAD.
    git('fetch','--no-tags','--no-write-fetch-head',CENTRAL_URL,CENTRAL_REF)
    req(git('rev-parse',CENTRAL_REF+'^{commit}').decode().strip()==CENTRAL_REF,'central commit mismatch')
    names=list(CENTRAL_PINS) if app is None else [app+'.mp4','posters/'+app+'.png']
    assets={name:git('show',CENTRAL_REF+':assets/intro-r7/'+name) for name in names}
    req(all(sha(b)==CENTRAL_PINS[n] for n,b in assets.items()),'central asset SHA-256 mismatch')
    return None,assets,{n:CENTRAL_PINS[n] for n in names}
def current(head,path): return git('show',head+':'+path)
def replace_once(b,old,new,path):
    req(b.count(old)==1,'source contract changed: '+path)
    return b.replace(old,new,1)
def media_changes(head,assets,pins):
    check_repo('OpsisMediaSuite')
    req(git('rev-parse',head+':icon.ico').decode().strip()==MEDIA_ICON,'Media Suite icon changed')
    req(sha(current(head,'renderer/intro/intro.webm'))==MEDIA_OLD,'Media Suite R6 changed')
    root='renderer/intro/'
    video=root+'intro-r7.mp4';poster=root+'poster-r7.png'
    changes={video:assets['Media-Suite.mp4'],poster:assets['posters/Media-Suite.png']}
    for p,b in changes.items():
        req(absent(head,p) or current(head,p)==b,'existing R7 asset differs: '+p)
    path=root+'index.html'
    changes[path]=replace_once(current(head,path),b'src="intro.webm" poster="poster.png"',b'src="intro-r7.mp4" poster="poster-r7.png"',path)
    path=root+'intro.css'
    changes[path]=replace_once(current(head,path),b'url(poster.png)',b'url(poster-r7.png)',path)
    path='intro-main.js'
    changes[path]=replace_once(current(head,path),b"if(!fs.existsSync(path.join(folder,'intro.webm')))",b"if(!fs.existsSync(path.join(folder,'intro-r7.mp4'))||!fs.existsSync(path.join(folder,'poster-r7.png')))",path)
    path='test/intro.test.js'
    old=current(head,path)
    req(MEDIA_OLD.encode() in old and b'central R7 candidate' not in old,'intro test contract changed')
    lines=["\ntest('central R7 candidate: exact assets and reduced-motion poster',()=>{"]
    for p,name in [(video,'Media-Suite.mp4'),(poster,'posters/Media-Suite.png')]:
        lines.append(" assert.equal(crypto.createHash('sha256').update(fs.readFileSync(path.join(root,'"+p+"'))).digest('hex'),'"+pins[name]+"');")
    lines.extend([" assert.ok(read('renderer/intro/index.html').includes('src=\"intro-r7.mp4\" poster=\"poster-r7.png\"'));",
                  " assert.ok(read('renderer/intro/intro.css').includes('url(poster-r7.png)'));",
                  " assert.ok(read('intro-main.js').includes(\"path.join(folder,'intro-r7.mp4')\"));","});",""])
    changes[path]=old.rstrip(b'\n')+b'\n'+'\n'.join(lines).encode()
    return changes
def absent(head,path): return not git('ls-tree',head,'--',path).strip()
def check_repo(repo):
    remote=git('remote','get-url','origin').decode().strip().removesuffix('.git')
    req(remote.lower() in {f'https://github.com/gs-applabs/{repo}'.lower(),f'git@github.com:gs-applabs/{repo}'.lower(),f'ssh://git@github.com/gs-applabs/{repo}'.lower()},'unexpected origin repository')
def replace_pin(b,old,new,path):
    matches=list(re.finditer(re.escape(old.encode()),b,re.I))
    req(len(matches)==1,'unexpected pin count: '+path)
    m=matches[0];return b[:m.start()]+(new.upper() if m.group().isupper() else new).encode()+b[m.end():]
def chronikologio_changes(head,assets,pins):
    check_repo('san-shmera')
    root='src/Chronikologio.Wpf/'
    video=root+'Assets/intro/intro.mp4'
    poster=root+'Assets/intro/poster-clean.png'
    req(git('rev-parse',head+':src/Chronikologio.Windows/chronikologio.ico').decode().strip()=='d7733fa6c922d7b03bb3497bfccf80857c797535','Chronikologio icon changed')
    old='00b9708964c7caa540edce7b9ed223f0101d083772292fd47140984b033f3d29'
    req(sha(current(head,video))==old,'Chronikologio old video mismatch')
    req(git('rev-parse',head+':'+poster).decode().strip()=='8fbafbfc62118bdbc49c05e04d89d7570c5b77d5','Chronikologio old poster mismatch')
    path=root+'IntroWindow.cs'
    project=current(head,root+'Chronikologio.Wpf.csproj')
    req(b'<None Include="Assets/intro/*" CopyToOutputDirectory="PreserveNewest" CopyToPublishDirectory="PreserveNewest"/>' in project,'Chronikologio publish contract changed')
    player=current(head,path)
    req(b'Path.Combine(Folder,"intro.mp4")' in player and b'Path.Combine(Folder,"poster-clean.png")' in player,'Chronikologio player paths changed')
    changes={video:assets['Chronikologio.mp4'],poster:assets['posters/Chronikologio.png'],
             path:replace_pin(player,old,pins['Chronikologio.mp4'],path)}
    found=git('grep','-i','-l',old,head,'--','src','installer','tools','.github').decode().splitlines()
    req(all(s.split(':',1)[1] in changes for s in found),'additional active Chronikologio pins must be reviewed')
    return changes
def kombos_changes(head,assets,pins):
    check_repo('Kombos')
    req(git('rev-parse',head+':kombos.ico').decode().strip()=='90dba28e63b621620ce99d4e086a8b1b8669627b','Kombos icon changed')
    req(absent(head,'IntroWindow.cs'),'Kombos player exists; reconcile first')
    video='Assets/intro/intro.mp4';poster='Assets/intro/poster-clean.png'
    req(absent(head,video) and absent(head,poster),'Kombos active assets exist; reconcile first')
    player=(Path(__file__).resolve().parent/'r7-adapters'/'KombosIntroWindow.cs').read_bytes()
    req(all(pins[n].encode() in player for n in ('Kombos.mp4','posters/Kombos.png')),'Kombos template hash mismatch')
    app=current(head,'App.xaml.cs')
    req(b'StartupUri="MainWindow.xaml"' in current(head,'App.xaml') and b'OnStartup(' not in app,'Kombos startup contract changed')
    app=replace_once(app,b'        protected override void OnSessionEnding',b'''        protected override void OnStartup(StartupEventArgs e)
        {
            if (e.Args.Length > 0 && e.Args[0] == "--installer-intro")
            {
                StartupUri = null;
                ShutdownMode = ShutdownMode.OnMainWindowClose;
                base.OnStartup(e);
                try { MainWindow = new IntroWindow(e.Args.Length > 1 ? e.Args[1] : null); MainWindow.Show(); }
                catch { Shutdown(); }
                return;
            }
            base.OnStartup(e);
        }

        protected override void OnSessionEnding''','App.xaml.cs')
    proj=replace_once(current(head,'Kombos.csproj'),b'<Resource Include="kombos.ico" />',b'<Resource Include="kombos.ico" />\n    <None Update="Assets/intro/*" CopyToOutputDirectory="PreserveNewest" CopyToPublishDirectory="PreserveNewest" />','Kombos.csproj')
    setup=current(head,'installer/Kombos.iss')
    req(b'--installer-intro' not in setup,'Kombos installer already wires an intro')
    messages='''[CustomMessages]
greek.PlayIntro=Προβολή εισαγωγής Κόμβου (15 δευτ.)
english.PlayIntro=Watch the Kombos introduction (15 s)
french.PlayIntro=Voir l’introduction Kombos (15 s)
german.PlayIntro=Kombos-Einführung ansehen (15 s)'''.encode()
    setup=replace_once(setup,b'[CustomMessages]',messages,'installer/Kombos.iss')
    run=r'''[Run]
Filename: "{app}\{#MyAppExeName}"; Parameters: "--installer-intro {language}"; Description: "{cm:PlayIntro}"; Flags: unchecked waituntilterminated postinstall skipifsilent runasoriginaluser; Check: IsNormalInstall'''.encode()
    setup=replace_once(setup,b'[Run]',run,'installer/Kombos.iss')
    changes={video:assets['Kombos.mp4'],poster:assets['posters/Kombos.png'],'IntroWindow.cs':player,
            'App.xaml.cs':app,'Kombos.csproj':proj,'installer/Kombos.iss':setup}
    import runpy
    prefs=runpy.run_path(str(Path(__file__).resolve().parent/'r7-adapters'/'kombos_preferences.py'))
    changes.update(prefs['changes'](head,current,replace_once))
    visual_test='Kombos.Tests/KombosIntroVisualTests.cs'
    req(absent(head,visual_test),'Kombos visual test already exists; reconcile first')
    changes[visual_test]=(Path(__file__).resolve().parent/'r7-adapters'/'KombosIntroVisualTests.cs').read_bytes()
    return changes
def changes_for(head,mode,app,raw,assets,pins):
    if mode=='archive':
        check_repo('gs-applabs'); root='assets/intro-r7/'
        changes={root+'Spectrum-R7-Recovered.zip':raw,root+'SHA256SUMS.txt':''.join(f'{pins[n]}  {n}\n' for n in sorted(pins)).encode()}
    elif mode=='stage':
        req(app in APPS and APPS[app], 'no authorized app repository');check_repo(APPS[app]);root='docs/recovery/r7/'
        changes={root+app+'.mp4':assets[app+'.mp4'],root+'poster.png':assets['posters/'+app+'.png'],root+'SHA256SUMS.txt':f"{pins[app+'.mp4']}  {app}.mp4\n{pins['posters/'+app+'.png']}  poster.png\n".encode()}
    else:
        if app=='Media-Suite': return media_changes(head,assets,pins)
        if app=='Chronikologio': return chronikologio_changes(head,assets,pins)
        if app=='Kombos': return kombos_changes(head,assets,pins)
        req(app=='GearWin','only GearWin, Media Suite, Chronikologio and Kombos have active-candidate adapters; use stage for other apps');check_repo('GearWin')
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
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('zip',nargs='?');p.add_argument('--central',action='store_true',help='fetch immutable published R7 assets from GitHub');p.add_argument('--mode',choices=['verify','archive','stage','candidate'],default='verify');p.add_argument('--app',choices=APPS);p.add_argument('--create-commit',action='store_true');a=p.parse_args()
    req(bool(a.zip)!=a.central,'provide exactly one of ZIP or --central')
    req(not(a.central and a.mode=='archive'),'archive mode requires original ZIP')
    req(a.mode=='verify' or a.mode=='archive' or a.app in APPS,'choose an app for stage or candidate')
    if a.central:
        raw,assets,pins=read_central(a.app if a.mode!='verify' else None);print(f'Central commit and {len(assets)}/{len(assets)} SHA-256: PASS')
    else:
        raw,assets,pins=read_zip(a.zip);print('ZIP and 20/20 members: PASS')
    if a.mode=='verify': return
    head=git('rev-parse','HEAD').decode().strip();changes=changes_for(head,a.mode,a.app,raw,assets,pins)
    print('Base:',head);print('Paths:',*sorted(changes),sep='\n')
    if a.create_commit: print('Detached commit:',commit(head,changes))
    print('No branch or working tree changed. Review before promotion.')
if __name__=='__main__': main()

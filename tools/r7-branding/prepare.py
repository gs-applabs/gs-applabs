#!/usr/bin/env python3
"""Stage corrected R7 review source, never overwrite the historical archive or active player."""
import argparse, hashlib, io, json, zipfile
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
ARCHIVE=ROOT/'assets/intro-r7/Spectrum-R7-Recovered-Source.zip'
ARCHIVE_BLOB='508a8ad2ccc88e11177ffd8248afca808894c508'
ARCHIVE_REF='df6ce0d2744a4029f0b09a68c515217c1aa2a6f1'
INPUT=ROOT/'assets/intro-r7/branding-inputs'
ARCHIVED={
 'App15-preview.ico':'6e9ae62e25909e871f9d79b9e5f57210f46878c2',
 'GW.ico':'ef2148e2e4e1210d0e6edaf7ca17429a389a98e6',
 'Media.ico':'fc93d91e2a35d9290019461106875e1c95c50215',
 'chrono.ico':'d7733fa6c922d7b03bb3497bfccf80857c797535',
 'enfia.ico':'a7b395feca416913646f34779cfb278a92c37add',
 'kombos.ico':'90dba28e63b621620ce99d4e086a8b1b8669627b',
 'news.ico':'5f837188189f4690009458b054f62859ae88528a',
}
LEGACY_SOURCE={
 'sphere.py':'8074dab17b7c97b3336303de7ed9b3b1774f3185',
 'identity.py':'01b69746a0f5a9c7a90f7a2ddc1dc010c6551df5',
 'finals.py':'618c94bd1900c9a3da7c3897cc88563e7f702e91',
 'validate.py':'bd0d15a0434f7f52ca67feed13af4fba98c719f8',
 'produce.sh':'d2f38e5b45049f341b56f1b7fba6a5b78c36907b',
}
REPLACEMENTS={
 'pgk.ico':(INPUT/'pgk.ico','a8c0f6b61d61b8f941490fa7c00db294a429e8c8'),
 'spectrum-glass-transparent.png':(INPUT/'spectrum-glass-transparent.png','ff6275e2ebe9e30f9b575ef1d34d304c03a558cc'),
 'GS-App-Labs-logo-horizontal.webp':(ROOT/'assets/GS-App-Labs-logo-horizontal.webp','dff319e73b7417eda10150dc59c15a634dd0221a'),
}
AUDIO='audio/OPSIS/OPSIS-Intro-A-V2-Blue-FHD-Sound.webm'
def blob(b):
    return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def require(b,pin,label):
    if blob(b)!=pin:raise ValueError('Git blob differs: '+label)
    return b
def build(out):
    raw=require(ARCHIVE.read_bytes(),ARCHIVE_BLOB,'archived source ZIP')
    payload={}
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        if len(z.namelist())!=17 or z.testzip() is not None:raise ValueError('Original ZIP member validation failed')
        for name,pin in {**ARCHIVED,**LEGACY_SOURCE}.items():
            data=require(z.read(name),pin,name)
            if name in ARCHIVED:payload[name]=data
        payload[AUDIO]=z.read(AUDIO)
    for name,(path,pin) in REPLACEMENTS.items():
        payload[name]=require(path.read_bytes(),pin,name)
    if hashlib.sha256(payload['GS-App-Labs-logo-horizontal.webp']).hexdigest()!='735abe69ce69ca8a22a3f408bdc3698d4ff46d1d45403a46c4748241292ab78e':
        raise ValueError('Corporate SHA-256 differs')
    for name in LEGACY_SOURCE:
        data=(Path(__file__).parent/name).read_bytes()
        if name.endswith('.py'):compile(data,name,'exec')
        payload[name]=data
    out.mkdir(parents=False,exist_ok=False)
    for name,data in payload.items():
        target=out/name
        target.parent.mkdir(parents=True,exist_ok=True)
        target.write_bytes(data)
    manifest={'state':'REVIEW_ONLY_NOT_RENDERED','archive_ref':ARCHIVE_REF,
      'archive_blob':ARCHIVE_BLOB,'files':{name:hashlib.sha256(data).hexdigest() for name,data in sorted(payload.items())},
      'excluded_unverified_icon':['EnterSoftOne']}
    (out/'branding-input-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
    print('Staged verified R7 branding review input:',out)
    print('Render with bash produce.sh in that directory. Native acceptance remains separate.')
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('output',type=Path,help='New review staging directory')
    build(p.parse_args().output.resolve())

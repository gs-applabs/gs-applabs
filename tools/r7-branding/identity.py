"""Pinned application artwork and authentic horizontal corporate mark (review only)."""
import hashlib
from pathlib import Path
from PIL import Image

files={'hellenika':'App15-preview.ico','gearwin':'GW.ico','media':'Media.ico',
       'home':'enfia.ico','chronikologio':'chrono.ico','crawler':'news.ico',
       'world-literature':'pgk.ico','kombos':'kombos.ico',
       'opsis':'spectrum-glass-transparent.png'}

def logo(key):
    with Image.open(files[key]) as im:
        if im.format=='ICO':
            size=max(im.ico.sizes(),key=lambda s:s[0]*s[1])
            return im.ico.getimage(size).convert('RGBA')
        if key!='opsis' or im.format!='PNG':
            raise ValueError('Unexpected icon format')
        out=im.convert('RGBA')
        if out.getchannel('A').getextrema()[0]!=0:
            raise ValueError('Spectrum alpha channel missing')
        return out

def corporate():
    path=Path('GS-App-Labs-logo-horizontal.webp')
    if hashlib.sha256(path.read_bytes()).hexdigest()!='735abe69ce69ca8a22a3f408bdc3698d4ff46d1d45403a46c4748241292ab78e':
        raise ValueError('Canonical corporate logo differs')
    with Image.open(path) as im:
        if im.size!=(1892,578) or im.mode!='RGBA':
            raise ValueError('Unexpected corporate lockup geometry')
        return im.copy()

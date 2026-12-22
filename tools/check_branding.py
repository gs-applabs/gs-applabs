"""Validate public profile and site branding without downloading third-party assets."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
import json
import hashlib
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
PAGES = ['index.html','showcase.html','support.html','features.html','features/index.html']+[p for slug in ['opsis','gearwin','media','crawler','kombos','chronikologio','hellenika','world-literature','enfia','opsis-ui'] for p in (slug+'.html',slug+'/index.html')]
PRODUCTS = ['opsis','gearwin','media','crawler','kombos','chronikologio','hellenika','world-literature']
# Source audit runs before feature media generation. The exact registry-backed
# poster paths are deferred here only; build/check_site.py and the staged
# public package validate their existence and manifest identity after generation.
features = json.loads((ROOT/'product-features.js').read_text(encoding='utf-8').split('=',1)[1].strip().rstrip(';'))
GENERATED_POSTERS = {
    f'assets/feature-demos/{slug}/{feature[0]}.webp'
    for slug, app in features.items() for feature in app['features']
}
assert len(GENERATED_POSTERS) == 109
errors = []
def require(condition, message):
    if not condition:
        errors.append(message)

class Images(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs = []
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        for key in ('src','srcset','data-image','poster','data-dark-src','data-light-src'):
            if key in attrs:
                self.refs.append(attrs[key])
        if tag == 'a' and attrs.get('href','').lower().endswith('.png'):
            self.refs.append(attrs['href'])
        if tag == 'meta' and attrs.get('property') == 'og:image':
            self.refs.append(attrs.get('content',''))
        if tag == 'img':
            require('alt' in attrs, 'Image missing alt attribute: '+attrs.get('src',''))

def check_ref(ref, page):
    path = urlsplit(ref).path
    require(not path.lower().endswith('.png'), f'{page}: legacy PNG {ref}')
    if not urlsplit(ref).netloc and path and not path.startswith('/'):
        resolved = ((ROOT / page).parent / unquote(path)).resolve()
        # Do not accept arbitrary missing paths or traversal outside the repo.
        generated = (resolved.is_relative_to(ROOT) and
                     resolved.relative_to(ROOT).as_posix() in GENERATED_POSTERS and
                     not urlsplit(ref).query and not urlsplit(ref).fragment)
        require(resolved.is_relative_to(ROOT) and (resolved.is_file() or generated),
                f'{page}: missing local {ref}')
    prefix = 'https://raw.githubusercontent.com/gs-applabs/gs-applabs/main/'
    if ref.startswith(prefix):
        require((ROOT / unquote(ref[len(prefix):])).is_file(),f'{page}: missing local raw asset {ref}')

def main():
    readme = (ROOT/'README.md').read_text(encoding='utf-8')
    require('prefers-color-scheme: dark' in readme and 'prefers-color-scheme: light' in readme,'README missing adaptive sources')
    require('BETA' in readme and 'Pagkosmia-Logotechnia-App' in readme and 'HELLENIKA' in readme,'README missing beta projects')
    for page in ['README.md']+PAGES:
        parser = Images()
        parser.feed((ROOT/page).read_text(encoding='utf-8'))
        for ref in parser.refs:
            check_ref(ref,page)
    for base in ['assets/banner','assets/seasonal/christmas','assets/seasonal/easter','assets/seasonal/summer']+['assets/projects/'+p for p in PRODUCTS]:
        for mode in ('light','dark'):
            path = ROOT/(base+'-'+mode+'.svg')
            try:
                ET.parse(path)
            except (OSError, ET.ParseError) as error:
                errors.append(str(error))
    catalog = (ROOT/'catalog.js').read_text(encoding='utf-8')
    apps = json.loads(catalog[catalog.index('['):catalog.rindex(']')+1])
    require(len(apps)==9,'Unexpected application catalogue count')
    require(sum(a.get('channel') in ('beta','development') for a in apps)==3,'Preview channel labels missing')
    for app in apps:
        for shot in app['shots']:
            require(shot.endswith('.webp'),f"{app['repo']}: non-WebP gallery entry {shot}")
    for p in ['gs-applabs','opsis','gearwin','media','crawler','kombos','chronikologio']:
        path = ROOT/'assets/showcase'/(p+'-social.webp')
        try:
            head = path.read_bytes()[:12]
            require(head[:4]==b'RIFF' and head[8:12]==b'WEBP',f'{path}: invalid WebP signature')
        except OSError as error:
            errors.append(str(error))
    # Recovered intro posters are exact archival application masters, not public
    # branding replacements. Admit only the ten pinned paths and bytes.
    registry = json.loads((ROOT/'docs/roadmap/R4.1/INTRO-R7-RECOVERY.json').read_text(encoding='utf-8'))
    allowed_names = {'Chronikologio','Crawler','ENFIA-Pro','EnterSoftOne','GearWin','HELLENIKA','Kombos','Literature','Media-Suite','OPSIS'}
    pins = {a['app']: a['poster_sha256'] for a in registry['apps']}
    require(set(pins) == allowed_names and len(registry['apps']) == 10, 'Unexpected R7 poster registry')
    # Owner-supplied canonical intro lockup; exact bytes, not a reconstruction.
    lockup = ROOT/'assets/GS-App-Labs-logo-horizontal.webp'
    require(lockup.is_file(), 'Missing owner-supplied horizontal intro logo')
    if lockup.is_file():
        data = lockup.read_bytes()
        require(len(data) == 29376 and hashlib.sha256(data).hexdigest() == '735abe69ce69ca8a22a3f408bdc3698d4ff46d1d45403a46c4748241292ab78e', 'Canonical horizontal intro logo bytes differ')
        require(data[:4] == b'RIFF' and data[8:12] == b'WEBP', 'Invalid horizontal intro WebP')
    archive = ROOT/'assets/intro-r7/posters'
    expected = {archive/(name+'.png') for name in allowed_names}
    actual = set((ROOT/'assets').rglob('*.png'))
    require(actual == expected, 'Unexpected PNG present or missing pinned archive poster: '+str(sorted(str(p.relative_to(ROOT)) for p in actual ^ expected)))
    for name in sorted(allowed_names):
        p = archive/(name+'.png')
        require(p.is_file() and not p.is_symlink() and hashlib.sha256(p.read_bytes()).hexdigest() == pins.get(name), 'R7 poster integrity mismatch: '+name)
    # check_ref and the WebP catalogue checks above still reject PNG in public pages.
    if errors:
        raise SystemExit('\n'.join(errors))
    print('Branding checks passed: 25 website pages, 12 adaptive pairs, 9 application listings, 7 social assets.')

if __name__ == '__main__':
    main()

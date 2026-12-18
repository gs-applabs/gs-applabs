"""Generate a self-contained bilingual offline manual from the existing feature registry."""
from pathlib import Path
from html import escape
import json
ROOT=Path(__file__).resolve().parents[1]
apps=json.loads((ROOT/'product-features.js').read_text(encoding='utf-8').split('=',1)[1].strip().rstrip(';'))
def e(v): return escape(str(v),quote=True)
parts=['<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>GS App Labs — Offline manual</title><style>body{font:16px/1.65 system-ui,sans-serif;max-width:76ch;padding:1rem;margin:auto;color:#14243a;background:#edf3f9}section{border-top:1px solid #8796ad;margin-top:2rem}article{padding:1rem 0;border-bottom:1px solid #bcc8d8}a{color:#145486}h1,h2,h3{line-height:1.2}nav{display:flex;flex-wrap:wrap;gap:.75rem}small{color:#4b617a}@media(prefers-color-scheme:dark){body{background:#101929;color:#edf3f9}a{color:#99dbff}small{color:#aabbd0}}</style></head><body><main id="main"><h1>GS App Labs — Offline manual</h1><p lang="el">Εγχειρίδιο εκτός σύνδεσης. Οι εφαρμογές και ο ιστότοπος βρίσκονται υπό ανάπτυξη. Δεν περιλαμβάνονται installers ή ζωντανά δεδομένα εκδόσεων.</p><p>Offline documentation only. Applications and website are under development. Installer downloads and live release data are not included. Development descriptions are not certification.</p><nav aria-label="Products">']
for slug,a in apps.items(): parts.append(f'<a href="#{e(slug)}">{e(a["name"])}</a>')
parts.append('</nav>')
for slug,a in apps.items():
    parts.append(f'<section id="{e(slug)}"><h2>{e(a["name"])}</h2>')
    for f in a['features']:
        stage='Development preview / Προεπισκόπηση ανάπτυξης' if f[10:] else 'Documented overview / Τεκμηριωμένη επισκόπηση'
        parts.append(f'<article id="{e(slug+"-"+f[0])}"><small>{e(stage)}</small><h3>{e(f[1])}</h3><p>{e(f[3])}</p><ol><li>{e(f[5])}</li><li>{e(f[7])}</li></ol><div lang="el"><h3>{e(f[2])}</h3><p>{e(f[4])}</p><ol><li>{e(f[6])}</li><li>{e(f[8])}</li></ol></div></article>')
    parts.append('</section>')
parts.append('</main></body></html>')
assert sum(len(a['features']) for a in apps.values())==109
(ROOT/'offline-guide.html').write_text('\n'.join(parts)+'\n',encoding='utf-8')
print('PASS: standalone bilingual offline guide, 109 feature entries; no installer links')

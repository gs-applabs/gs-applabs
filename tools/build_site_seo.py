"""Add deployment-specific metadata to the staged public package.

A canonical base is optional, never inferred from the repository name.
No external dependencies. Never modify source pages or release metadata.
"""
import argparse,json,re
from html import escape
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree import ElementTree as ET
def canonical_base(value):
    if not value:return None
    u=urlsplit(value)
    if u.scheme!='https' or not u.hostname or u.username or u.password or u.query or u.fragment or u.port not in (None,443):
        raise ValueError('Canonical base must be an HTTPS site URL')
    if not re.fullmatch(r'[A-Za-z0-9.-]+',u.hostname) or not re.fullmatch(r'/(?:[A-Za-z0-9_-]+/)*',u.path.rstrip('/')+'/'):
        raise ValueError('Unsupported canonical host/path')
    return value.rstrip('/')+'/'
def build(root,base=None):
    base=canonical_base(base)
    features=json.loads((root/'product-features.js').read_text(encoding='utf-8').split('=',1)[1].strip().rstrip(';'))
    routes={'index.html':'','support.html':'support.html','showcase.html':'showcase.html','features/index.html':'features/'}
    routes.update({slug+'/index.html':slug+'/' for slug in features})
    aliases={'features.html':'features/',**{slug+'.html':slug+'/' for slug in features}}
    for page,route in {**routes,**aliases}.items():
        file=root/page
        html=file.read_text(encoding='utf-8')
        assert '</head>' in html,page
        metadata=['<meta name="referrer" content="strict-origin-when-cross-origin">','<meta http-equiv="Content-Security-Policy" content="object-src \'none\'; base-uri \'self\'; form-action \'none\'">']
        if page in aliases:metadata.append('<meta name="robots" content="noindex,follow">')
        if base:
            url=base+route
            metadata.extend([f'<link rel="canonical" href="{escape(url,quote=True)}">',f'<meta property="og:url" content="{escape(url,quote=True)}">'])
        if page=='index.html':
            organization={'@context':'https://schema.org','@type':'Organization','name':'GS App Labs','sameAs':['https://github.com/gs-applabs']}
            if base:organization['url']=base
            metadata.append('<script type="application/ld+json">'+json.dumps(organization,ensure_ascii=False).replace('<','\\u003c')+'</script>')
        file.write_text(html.replace('</head>',''.join(metadata)+'</head>',1),encoding='utf-8')
    robots='User-agent: *\nDisallow: /offline-guide.html\n'
    if base:
        ns='http://www.sitemaps.org/schemas/sitemap/0.9';ET.register_namespace('',ns)
        sitemap=ET.Element('{'+ns+'}urlset')
        for route in sorted(routes.values()):
            ET.SubElement(ET.SubElement(sitemap,'{'+ns+'}url'),'{'+ns+'}loc').text=base+route
        ET.ElementTree(sitemap).write(root/'sitemap.xml',encoding='utf-8',xml_declaration=True)
        robots='User-agent: *\nDisallow: '+urlsplit(base).path+'offline-guide.html\nSitemap: '+base+'sitemap.xml\n'
    (root/'robots.txt').write_text(robots,encoding='utf-8')
    return {'robots.txt'}|({'sitemap.xml'} if base else set())
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('directory',type=Path);p.add_argument('--base');a=p.parse_args()
    print('SEO files:',sorted(build(a.directory,a.base)))

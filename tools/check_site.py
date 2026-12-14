"""Static integrity checks for the GS App Labs website."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit,unquote
import json,re
root=Path(__file__).resolve().parents[1]
apps={"Opsis","GearWin","OpsisMediaSuite","OpsisNewsCrawler","Kombos","san-shmera"}
pages=["index.html","opsis.html","gearwin.html","media.html","crawler.html","kombos.html","chronikologio.html","support.html","showcase.html","crawler/index.html","chronikologio/index.html"]
data=json.loads((root/"release-data.js").read_text().split("=",1)[1].strip().rstrip(";"))
assert set(data["releases"])==apps
for repo,r in data["releases"].items():
    assert r["installer"]["url"].startswith(f"https://github.com/gs-applabs/{repo}/releases/download/")
    assert r["installer"]["size"]>0
    assert not re.search("alpha|beta|preview|rc",r["tag"],re.I)
    if r["checksum"]: assert r["checksum"]==r["installer"]["url"]+".sha256"
class Check(HTMLParser):
    def __init__(self,page):super().__init__();self.ids=set();self.parent=(root/page).parent
    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        if "id" in attrs:
            assert attrs["id"] not in self.ids,attrs["id"]
            self.ids.add(attrs["id"])
        for attr in ("src","href","data-image","poster","data-dark-src","data-light-src"):
            val=attrs.get(attr)
            if not val:continue
            u=urlsplit(val)
            if u.scheme:
                assert u.scheme=="https",val
                assert u.hostname in ("github.com","raw.githubusercontent.com"),val
                bits=u.path.strip("/").split("/")
                if bits and bits[0]=="gs-applabs" and len(bits)>1 and bits[1] not in ("gs-applabs",*apps):
                    raise AssertionError("Unexpected repository: "+val)
            elif u.path:
                target=(self.parent/unquote(u.path)).resolve()
                assert target.is_relative_to(root),val
                assert target.is_file() or (target.is_dir() and (target/"index.html").is_file()),val
        if tag=="img":assert "alt" in attrs
for page in pages:
    c=Check(page);c.feed((root/page).read_text(encoding="utf-8"))
    assert "main" in c.ids,page
features=json.loads((root/"product-features.js").read_text(encoding="utf-8").split("=",1)[1].strip().rstrip(";"))
assert set(features)=={"crawler","chronikologio"}
for slug, expected, repo in [("crawler",14,"OpsisNewsCrawler"),("chronikologio",10,"san-shmera")]:
    app=features[slug]
    assert app["repo"]==repo and re.fullmatch(r"[a-f0-9]{40}",app["ref"])
    assert len(app["features"])==expected
    ids=set()
    for f in app["features"]:
        assert len(f) in (10,11) and re.fullmatch(r"[a-z0-9-]+",f[0]) and f[0] not in ids
        ids.add(f[0])
        assert all(isinstance(s,str) and s.strip() for s in f[1:9])
        for shot in f[9]:
            assert len(shot) in (3,4)
            for p in [shot[0]]+(shot[3:] if len(shot)==4 else []):
                assert re.fullmatch(r"[A-Za-z0-9_/-]+\.webp",p) and ".." not in p
    for p in [root/(slug+".html"),root/slug/"index.html"]:
        assert ('data-product-tour="'+slug+'"') in p.read_text(encoding="utf-8")
print("PASS: eleven pages, public repository allowlist, asset/link integrity and 24 bilingual feature groups")

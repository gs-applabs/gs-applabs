"""Static integrity checks for the GS App Labs website."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit,unquote
import json,re
root=Path(__file__).resolve().parents[1]
apps={"Opsis","GearWin","OpsisMediaSuite","OpsisNewsCrawler","Kombos","san-shmera"}
pages=["index.html","opsis.html","gearwin.html","media.html","crawler.html","kombos.html","chronikologio.html","support.html","showcase.html"]
data=json.loads((root/"release-data.js").read_text().split("=",1)[1].strip().rstrip(";"))
assert set(data["releases"])==apps
for repo,r in data["releases"].items():
    assert r["installer"]["url"].startswith(f"https://github.com/gs-applabs/{repo}/releases/download/")
    assert r["installer"]["size"]>0
    assert not re.search("alpha|beta|preview|rc",r["tag"],re.I)
    if r["checksum"]: assert r["checksum"]==r["installer"]["url"]+".sha256"
class Check(HTMLParser):
    def __init__(self):super().__init__();self.ids=set()
    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        if "id" in attrs:
            assert attrs["id"] not in self.ids,attrs["id"]
            self.ids.add(attrs["id"])
        for attr in ("src","href","data-image","poster"):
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
                assert (root/unquote(u.path)).is_file(),val
        if tag=="img":assert "alt" in attrs
for page in pages:
    c=Check();c.feed((root/page).read_text(encoding="utf-8"))
    assert "main" in c.ids,page
print("PASS: nine pages, public repository allowlist and asset/link integrity")

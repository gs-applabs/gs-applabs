"""Static integrity checks for the GS App Labs website."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit,unquote
import json,re
root=Path(__file__).resolve().parents[1]
apps={"Opsis","GearWin","OpsisMediaSuite","OpsisNewsCrawler","Kombos","san-shmera"}
preview_repos={"HELLENIKA","Pagkosmia-Logotechnia-App","EnfiaPro","Opsis.UI-public"}
products={"crawler":(16,"OpsisNewsCrawler"),"chronikologio":(13,"san-shmera"),"opsis":(14,"Opsis"),"gearwin":(12,"GearWin"),"media":(10,"OpsisMediaSuite"),"kombos":(9,"Kombos"),"hellenika":(11,"HELLENIKA"),"world-literature":(10,"Pagkosmia-Logotechnia-App"),"enfia":(9,"EnfiaPro"),"opsis-ui":(5,"Opsis.UI-public")}
pages=["index.html","support.html","showcase.html","features.html","features/index.html"]+[p for slug in products for p in (slug+".html",slug+"/index.html")]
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
                if bits and bits[0]=="gs-applabs" and len(bits)>1 and bits[1] not in ("gs-applabs",*apps,*preview_repos):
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
assert set(features)==set(products)
assert sum(len(a["features"]) for a in features.values())==109
for slug,(expected,repo) in products.items():
    app=features[slug]
    assert app["repo"]==repo and re.fullmatch(r"[a-f0-9]{40}",app["ref"])
    assert len(app["features"])==expected
    if slug in {"hellenika","world-literature"}:
        assert app["roadmapPreview"]=={"target":"1.5.0","revision":"R4.1","status":"development-only","noInstaller":True}
    if repo in preview_repos: assert app["channel"] in {"beta","development","library"}
    if repo in {"Pagkosmia-Logotechnia-App","EnfiaPro","Opsis.UI-public"}:
        assert app["hero"] is None and all(not f[9] for f in app["features"])
    for key,override in app.get("captureOverrides",{}).items():
        assert key=="wpf" and repo=="san-shmera" and re.fullmatch(r"[a-f0-9]{40}",override["ref"])
        assert override["directory"]=="docs/website-previews/wpf-80eae07/"
    for feature_id,source in app.get("featureSources",{}).items():
        assert feature_id in {f[0] for f in app["features"]}
        assert set(source)=={"ref","path"} and re.fullmatch(r"[a-f0-9]{40}",source["ref"])
        assert all(re.fullmatch(r"[A-Za-z0-9_.-]+",p) and p not in {".",".."} for p in source["path"].split("/"))
    ids=set()
    for f in app["features"]:
        if len(f)==11 and isinstance(f[10],str):
            assert f[10] in {"planned-r4","preview-r41"} and not f[9]
            if f[10]=="preview-r41": assert slug in {"hellenika","world-literature"}
        assert len(f) in (10,11) and re.fullmatch(r"[a-z0-9-]+",f[0]) and f[0] not in ids
        ids.add(f[0])
        assert all(isinstance(s,str) and s.strip() for s in f[1:9])
        for shot in f[9]:
            assert len(shot) in (3,4)
            for p in [shot[0]]+(shot[3:] if len(shot)==4 else []):
                assert re.fullmatch(r"[A-Za-z0-9_/-]+\.webp",p) and ".." not in p
    for p in [root/(slug+".html"),root/slug/"index.html"]:
        html=p.read_text(encoding="utf-8")
        assert ('data-product-tour="'+slug+'"') in html
        assert 'class="development-notice"' in html and 'class="product-stage"' in html
        if repo in preview_repos: assert 'data-download=' not in html
assert 'class="development-notice"' in (root/"index.html").read_text(encoding="utf-8")
print("PASS: 23 pages, nine apps and developer library, 109 bilingual feature groups; public-release allowlist and development labels")

assert "feature-explorer.js" in (root/"features/index.html").read_text(encoding="utf-8")

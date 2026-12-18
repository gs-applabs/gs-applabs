"""Verify optional SourceForge replicas against approved GitHub asset digests.

No upload, account creation or release approval. Empty configuration is a safe no-op.
A failed or delayed mirror never replaces the canonical GitHub download.
"""
import hashlib,json,os,re,tempfile,time,urllib.request
from pathlib import Path
from urllib.parse import urlsplit
ROOT=Path(__file__).resolve().parents[1]
PART=re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")
PROJECT=re.compile(r"[a-z0-9][a-z0-9-]{1,39}")
TAG=re.compile(r"v[0-9]+(?:\.[0-9]+){1,3}")
DIGEST=re.compile(r"[a-f0-9]{64}")
def validate_url(url):
    u=urlsplit(url)
    h=u.hostname or ""
    if (u.scheme!="https" or u.username or u.password or u.port not in (None,443)
        or not (h=="downloads.sourceforge.net" or h.endswith(".dl.sourceforge.net"))):
        raise ValueError("Unapproved mirror redirect")
    return url
class Redirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,req,fp,code,msg,headers,newurl):
        return super().redirect_request(req,fp,code,msg,headers,validate_url(newurl))
def downloaded_digest(url,expected):
    opener=urllib.request.build_opener(Redirect())
    digest=hashlib.sha256();count=0;deadline=time.monotonic()+180
    req=urllib.request.Request(validate_url(url),headers={"User-Agent":"GS-App-Labs-Mirror-Verification","Accept-Encoding":"identity"})
    with opener.open(req,timeout=20) as res:
        validate_url(res.geturl())
        while True:
            if time.monotonic()>deadline: raise TimeoutError("Mirror verification deadline")
            chunk=res.read(1024*1024)
            if not chunk:break
            count+=len(chunk)
            if count>expected:raise ValueError("Replica too large")
            digest.update(chunk)
    if count!=expected:raise ValueError("Replica size differs")
    return digest.hexdigest()
def replica(repo,r,approved,config,download=downloaded_digest):
    if set(config)!={"project","prefix"} or not isinstance(config["project"],str) or not PROJECT.fullmatch(config["project"]):
        raise ValueError("Invalid reviewed SourceForge project")
    prefix=config["prefix"]
    if not isinstance(prefix,list) or len(prefix)>6 or any(not isinstance(p,str) or not PART.fullmatch(p) or p in (".","..") for p in prefix):
        raise ValueError("Invalid reviewed SourceForge path prefix")
    if not approved:return None
    a=r["installer"];tag=r["tag"];spec=approved["installer"]
    if (not TAG.fullmatch(tag) or not PART.fullmatch(a["name"]) or
        approved["tag"]!=tag or spec["name"]!=a["name"] or spec["bytes"]!=a["size"] or
        not isinstance(a.get("sha256"),str) or not DIGEST.fullmatch(a["sha256"]) or
        spec["sha256"]!=a["sha256"] or type(a["size"]) is not int or not 0<a["size"]<=1073741824):
        raise ValueError("Mirror has no matching approved canonical identity")
    expected=f"https://github.com/gs-applabs/{repo}/releases/download/{tag}/{a['name']}"
    if a["url"]!=expected:raise ValueError("Canonical URL mismatch")
    path="/".join([*prefix,tag,a["name"]]);project=config["project"]
    direct=f"https://downloads.sourceforge.net/project/{project}/{path}"
    if download(direct,a["size"])!=a["sha256"]:raise ValueError("Mirror SHA-256 mismatch")
    return {"project":project,"path":path,"tag":tag,"bytes":a["size"],"sha256":a["sha256"],
            "url":f"https://sourceforge.net/projects/{project}/files/{path}/download"}
def main():
    file=ROOT/"release-data.js"
    original=json.loads(file.read_text(encoding="utf-8").split("=",1)[1].strip().rstrip(";"))
    config=json.loads((ROOT/"distribution/sourceforge-projects.json").read_text(encoding="utf-8"))
    approvals=json.loads((ROOT/"distribution/catalogue-approvals.json").read_text(encoding="utf-8"))["approved"]
    if set(config)!={"schema","projects"} or config["schema"]!=1 or not isinstance(config["projects"],dict) or set(config["projects"])-set(original["releases"]):
        raise ValueError("Invalid mirror configuration scope")
    import copy
    current=copy.deepcopy(original)
    for repo,r in current["releases"].items():
        r.pop("mirror",None)
        if repo not in config["projects"]:continue
        try:
            m=replica(repo,r,approvals.get(repo),config["projects"][repo])
            if m:r["mirror"]=m;print(repo+": replica digest verified")
            else:print(repo+": replica not admitted (no matching reviewed release)")
        except Exception as exc:
            print(repo+": replica withheld: "+type(exc).__name__+": "+str(exc))
    if current==original:
        print("Mirror catalogue unchanged.");return
    tmp=None
    try:
        with tempfile.NamedTemporaryFile(mode="w",encoding="utf-8",dir=file.parent,delete=False) as handle:
            tmp=Path(handle.name);handle.write("window.GS_RELEASES = "+json.dumps(current,ensure_ascii=False,indent=2)+";\n");handle.flush();os.fsync(handle.fileno())
        os.replace(tmp,file)
    finally:
        if tmp is not None and tmp.exists():tmp.unlink()
if __name__=="__main__":main()

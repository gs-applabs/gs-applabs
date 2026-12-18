"""Synchronize static download fallbacks in the staged site only.

The existing refresh/approval pipeline remains the authority for release admission.
Never discover, promote, or download a new installer here.
"""
import json,re
from html import escape
from pathlib import Path
REPOS={"Opsis","GearWin","OpsisMediaSuite","OpsisNewsCrawler","Kombos","san-shmera"}
TAG=re.compile(r"v[0-9]+(?:\.[0-9]+){1,3}")
NAME=re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")
LINK=re.compile(r'<a\b[^<>]*\bdata-(download|checksum|release|portable)="([^"]+)"[^<>]*>',re.I)
VALUE=re.compile(r'<(span|td)\b([^<>]*\bdata-(version|size|count)="([^"]+)"[^<>]*)>[^<>]*</\1>',re.I)
def validate(repo,r):
    tag=r["tag"];a=r["installer"];name=a["name"]
    assert isinstance(tag,str) and TAG.fullmatch(tag) and isinstance(name,str) and NAME.fullmatch(name) and re.search(r"setup.*\.exe$",name,re.I)
    prefix=f"https://github.com/gs-applabs/{repo}/releases/"
    exact=prefix+"download/"+tag+"/"+name
    assert a["url"]==exact and r["checksum"]==exact+".sha256" and r["release"]==prefix+"tag/"+tag
    assert type(a["size"]) is int and 0<a["size"]<=1073741824
    assert type(a["downloads"]) is int and a["downloads"]>=0
    assert a.get("sha256") is None or re.fullmatch(r"[a-f0-9]{64}",a["sha256"])
    if r.get("portable") is not None:
        p=prefix+"download/"+tag+"/"
        assert r["portable"].startswith(p) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*-portable\.zip",r["portable"][len(p):],re.I)
def sync_html(html,releases):
    def link(m):
        kind,repo=m.groups();r=releases[repo]
        url=r["installer"]["url"] if kind=="download" else r.get(kind)
        tag=m[0]
        if url is None:
            tag=re.sub(r'\s+href="[^"]*"','',tag,count=1)
            if not re.search(r'\s+hidden(?:\s|=|>)',tag):tag=tag[:-1]+" hidden>"
            return tag
        assert tag.count('href="')==1 or kind=="portable",tag
        tag=re.sub(r'\s+hidden(?=\s|>)','',tag)
        if 'href="' in tag:return re.sub(r'href="[^"]*"',lambda _: 'href="'+escape(url,quote=True)+'"',tag,count=1)
        return tag[:-1]+' href="'+escape(url,quote=True)+'">'
    def value(m):
        tag,attrs,kind,repo=m.groups();r=releases[repo]
        text={"version":r["tag"],"size":f'{r["installer"]["size"]/1e6:.1f} MB',"count":str(r["installer"]["downloads"])}[kind]
        return f"<{tag}{attrs}>{escape(text)}</{tag}>"
    return VALUE.sub(value,LINK.sub(link,html))
def sync(root,pages):
    data=json.loads((root/"release-data.js").read_text(encoding="utf-8").split("=",1)[1].strip().rstrip(";"))["releases"]
    assert set(data)==REPOS
    for repo,r in data.items():validate(repo,r)
    changed=0
    for page in sorted(pages):
        file=root/page;old=file.read_text(encoding="utf-8")
        new=sync_html(old,data)
        if new!=old:file.write_text(new,encoding="utf-8");changed+=1
    print("PASS: synchronized approved catalogue fallback metadata on",changed,"staged pages")

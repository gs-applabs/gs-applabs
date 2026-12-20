"""Report-only contrast screening of rendered backgrounds for axe incomplete nodes.

A viewport sample is not a WCAG pass. Preserve original computed color and hide
text fill only while capturing the background; exclude ambiguous paint states.
Do not infer results for unmeasured nodes, offscreen text or icons.
"""
import io,math,re
from functools import lru_cache
from PIL import Image
LUT=tuple(v/255/12.92 if v/255<=.04045 else ((v/255+.055)/1.055)**2.4 for v in range(256))
@lru_cache(maxsize=16384)
def luminance(rgb):
    return sum(LUT[x]*w for x,w in zip(rgb,(.2126,.7152,.0722)))
def contrast(a,b):
    hi,lo=sorted((luminance(tuple(a)),luminance(tuple(b))),reverse=True)
    return (hi+.05)/(lo+.05)
assert abs(contrast((0,0,0),(255,255,255))-21)<1e-10
assert contrast((255,255,255),(255,255,255))==1
assert abs(contrast((0,0,0),(119,119,119))-4.68949989)<1e-6

COLLECT=r"""(targets)=>{
 const output=[];
 for(const item of targets){
  let e;try{e=document.querySelector(item.selector)}catch{}if(!e)continue;
  const s=getComputedStyle(e),rects=[];
  if(s.visibility!=='visible'||s.display==='none')continue;
  let ok=true;for(let a=e;a;a=a.parentElement){const t=getComputedStyle(a);
    if(+t.opacity!==1||t.mixBlendMode!=='normal'||t.filter!=='none'||t.textShadow!=='none'){ok=false;break}}
  if(!ok)continue;
  const fg=s.color.match(/^rgb\((\d+),\s*(\d+),\s*(\d+)\)$/);
  if(!fg||s.webkitTextFillColor!==s.color)continue;
  for(const n of e.childNodes){
   if(n.nodeType!==3||!n.textContent.trim())continue;
   const range=document.createRange();range.selectNodeContents(n);
   for(const r of range.getClientRects()){
    if(r.width<3||r.height<3||r.left<1||r.top<1||r.right>innerWidth-1||r.bottom>innerHeight-1)continue;
    const points=[[(r.left+r.right)/2,(r.top+r.bottom)/2],[r.left+1,r.top+1],[r.right-1,r.bottom-1]];
    if(!points.every(([x,y])=>{const top=document.elementFromPoint(x,y);return top&&(top===e||e.contains(top))}))continue;
    rects.push([r.left,r.top,r.right,r.bottom]);
   }
  }
  if(rects.length)output.push({...item,fg:fg.slice(1).map(Number),text:e.textContent.trim().slice(0,100),fontSize:parseFloat(s.fontSize),fontWeight:parseInt(s.fontWeight),rects});
 }
 return output;
}"""
def sample_case(page,result):
    reasons={}
    candidates=[]
    for rule in result.get("incomplete",[]):
        if rule["id"]!="color-contrast":continue
        for node in rule["nodes"]:
            for check in node["any"]:
                if check["id"]!="color-contrast":continue
                data=check.get("data") or {}
                key=data.get("messageKey","unknown")
                reasons[key]=reasons.get(key,0)+1
                if key=="nonBmp" or len(node["target"])!=1 or not isinstance(node["target"][0],str):continue
                candidates.append({"selector":node["target"][0],"reason":key,
                    "expected":3.0 if data.get("expectedContrastRatio")=="3:1" else 4.5})
    seen={}
    height=page.evaluate("Math.max(0,document.documentElement.scrollHeight-innerHeight)")
    positions=sorted({0,min(750,height),round(height/2),height})
    initial=page.evaluate("scrollY")
    try:
        for y in positions:
            page.evaluate("(y)=>window.scrollTo({top:y,behavior:'instant'})",y)
            page.wait_for_timeout(40)
            rects=page.evaluate(COLLECT,candidates)
            actual_y=page.evaluate("scrollY")
            if not rects:continue
            style=page.add_style_tag(content="*{-webkit-text-fill-color:transparent!important;text-shadow:none!important}")
            try:
                png=page.screenshot(animations="disabled",caret="hide",scale="css",timeout=15000)
                image=Image.open(io.BytesIO(png)).convert("RGB")
            finally:
                style.evaluate("(el)=>el.remove()")
            for r in rects:
                mins=[];maxs=[]
                for x1,y1,x2,y2 in r.pop("rects"):
                    box=(math.ceil(x1),math.ceil(y1),math.floor(x2),math.floor(y2))
                    if box[2]<=box[0] or box[3]<=box[1]:continue
                    colors=image.crop(box).getcolors(maxcolors=(box[2]-box[0])*(box[3]-box[1]))
                    values=[contrast(r["fg"],color) for count,color in colors]
                    if values:mins.append(min(values));maxs.append(max(values))
                if not mins:continue
                r.update(min_ratio=round(min(mins),3),max_ratio=round(max(maxs),3),
                         scroll_y=actual_y,below_screening_threshold=min(mins)<r["expected"])
                key=r["selector"]
                if key not in seen or r["min_ratio"]<seen[key]["min_ratio"]:seen[key]=r
    finally:
        page.evaluate("(y)=>window.scrollTo({top:y,behavior:'instant'})",initial)
    return {"check_reasons":reasons,"candidate_nodes":len(candidates),
            "sampled_selectors":len(seen),"measurements":list(seen.values()),
            "below_threshold_samples":sum(r["below_screening_threshold"] for r in seen.values())}

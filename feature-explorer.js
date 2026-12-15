(()=>{'use strict';
const q=s=>document.querySelector(s),root=document.documentElement,query=q('#feature-query'),product=q('#feature-product'),stage=q('#feature-stage'),results=q('#feature-results'),count=q('#feature-result-count');
if(!query||!window.GS_PRODUCT_FEATURES)return;
const base=new URL('./',document.querySelector('script[src$="feature-explorer.js"]').src);
const apps=Object.entries(window.GS_PRODUCT_FEATURES);
const norm=s=>String(s).normalize('NFD').replace(/\p{M}/gu,'').toLocaleLowerCase().replace(/ς/g,'σ');
const labels={all:['All stages','Όλα τα στάδια'],documented:['Documented overview','Τεκμηριωμένη επισκόπηση'],development:['Development documentation','Τεκμηρίωση ανάπτυξης'],r4:['R4 roadmap objective','Στόχος R4'],r41:['R4.1 · 1.5 development preview','R4.1 · προεπισκόπηση ανάπτυξης 1.5']};
const records=apps.flatMap(([slug,a])=>a.features.map(f=>({slug,name:a.name,f,stage:f[10]==='preview-r41'?'r41':f[10]==='planned-r4'?'r4':f[10]?'development':'documented',hay:norm([a.name,slug,...f.slice(0,9)].join(' '))})));
function el(tag,txt,cls){const node=document.createElement(tag);if(txt!==undefined)node.textContent=txt;if(cls)node.className=cls;return node}
function options(sel,pairs,selected){sel.replaceChildren(...pairs.map(([v,t])=>{const o=el('option',t);o.value=v;return o}));sel.value=pairs.some(([v])=>v===selected)?selected:'all'}
function render(){const i=root.lang==='el'?1:0;const terms=norm(query.value.trim()).split(/\s+/).filter(Boolean);
const matches=records.filter(r=>(product.value==='all'||r.slug===product.value)&&(stage.value==='all'||r.stage===stage.value)&&terms.every(t=>r.hay.includes(t)));
count.textContent=i?matches.length+' από '+records.length+' λειτουργίες':matches.length+' of '+records.length+' features';
results.replaceChildren(...matches.map(r=>{const a=el('article',undefined,'explorer-result');a.dataset.product=r.slug;a.dataset.stage=r.stage;
const meta=el('div',r.name,'eyebrow'),h=el('h2'),link=el('a',r.f[1+i]);link.href=new URL(r.slug+'/#'+r.f[0],base).href;h.append(link);
a.append(meta,h,el('span',labels[r.stage][i],'stage'),el('p',r.f[3+i],'fine'));return a}));
if(!matches.length)results.append(el('p',i?'Δεν βρέθηκαν λειτουργίες.':'No matching features.'));
}
function locale(){const i=root.lang==='el'?1:0;const p=product.value||'all',s=stage.value||'all';options(product,[['all',i?'Όλες οι εφαρμογές':'All products'],...apps.map(([slug,a])=>[slug,a.name])],p);options(stage,Object.entries(labels).map(([v,t])=>[v,t[i]]),s);query.placeholder=i?'π.χ. ημερολόγιο, αναγνώστης':'e.g. calendar, reader';render()}
const params=new URLSearchParams(location.search);locale();if(params.has('q'))query.value=params.get('q').slice(0,200);if(apps.some(([slug])=>slug===params.get('product')))product.value=params.get('product');if(Object.hasOwn(labels,params.get('stage')))stage.value=params.get('stage');render();
query.addEventListener('input',render);product.addEventListener('change',render);stage.addEventListener('change',render);q('#feature-reset').addEventListener('click',()=>{query.value='';product.value=stage.value='all';render();query.focus()});
new MutationObserver(locale).observe(root,{attributes:true,attributeFilter:['lang']});
})();

(()=>{'use strict';const q=s=>document.querySelector(s),all=s=>[...document.querySelectorAll(s)];const get=(k,f)=>{try{return localStorage.getItem(k)||f}catch{return f}};const set=(k,v)=>{try{localStorage.setItem(k,v)}catch{}};let lang=get('gs-lang',navigator.language.startsWith('el')?'el':'en');if(!['el','en'].includes(lang))lang='en';const systemTheme=matchMedia('(prefers-color-scheme: light)');let theme=get('gs-theme',systemTheme.matches?'light':'dark');systemTheme.addEventListener('change',()=>{if(!get('gs-theme','')){theme=systemTheme.matches?'light':'dark';apply()}});if(!['dark','light','glass'].includes(theme))theme='dark';const data=window.GS_RELEASES||{};function apply(){document.documentElement.lang=lang;document.documentElement.dataset.theme=theme;all('[data-en][data-el]').forEach(x=>{x.textContent=x.dataset[lang]});q('#lang').textContent=lang==='en'?'EL':'EN';q('#theme').textContent={dark:'☀',light:'◇',glass:'☾'}[theme];q('#theme').title=(lang==='el'?'Θέμα: ':'Theme: ')+theme;q('#theme').setAttribute('aria-label',lang==='el'?'Αλλαγή θέματος εμφάνισης':'Change appearance theme');q('#lang').setAttribute('aria-label',lang==='el'?'Switch to English':'Αλλαγή στα ελληνικά');const menu=q('#gs-mobile-nav');if(menu)menu.setAttribute('aria-label',lang==='el'?'Μενού πλοήγησης':'Navigation menu');all('[data-scroll-region]').forEach(x=>x.setAttribute('aria-label',lang==='el'?'Πίνακας με οριζόντια κύλιση':'Horizontally scrollable table'));if(q('#search'))q('#search').placeholder=lang==='el'?'Αναζήτηση εφαρμογών':'Search applications';if(q('#updated'))q('#updated').textContent=(lang==='el'?'Τελευταία ενημέρωση καταλόγου: ':'Catalogue last refreshed: ')+(data.updated||'—');}q('#lang').addEventListener('click',()=>{lang=lang==='en'?'el':'en';set('gs-lang',lang);apply();filter()});q('#theme').addEventListener('click',()=>{theme=['dark','light','glass'][(['dark','light','glass'].indexOf(theme)+1)%3];set('gs-theme',theme);apply()});let cat='all';function filter(){let term=(q('#search')?.value||'').trim().toLocaleLowerCase();let shown=0;all('.appcard').forEach(x=>{const a=(window.GS_APPS||[]).find(a=>a.id===x.dataset.app);const hay=[a?.name,...(a?.en||[]),...(a?.el||[])].join(' ').toLocaleLowerCase();x.hidden=!(cat==='all'||x.dataset.category===cat)||!hay.includes(term);if(!x.hidden)shown++});if(q('#no-results'))q('#no-results').hidden=shown>0}q('#search')?.addEventListener('input',filter);all('[data-filter]').forEach(x=>x.addEventListener('click',()=>{cat=x.dataset.filter;all('[data-filter]').forEach(b=>b.setAttribute('aria-pressed',String(b===x)));filter()}));/* Exact catalogue identity: a malformed record must never substitute
another product or redirect to releases/latest. */
const releaseRepos=new Set(['Opsis','GearWin','OpsisMediaSuite','OpsisNewsCrawler','Kombos','san-shmera']);
function releaseRecord(repo){
 const r=data.releases?.[repo];
 if(!releaseRepos.has(repo)||!r||typeof r.tag!=='string'||!/^v[0-9]+(?:\.[0-9]+){1,3}$/.test(r.tag))return null;
 const installer=r.installer;
 if(!installer||typeof installer.name!=='string'||!(/^[A-Za-z0-9][A-Za-z0-9._-]*$/).test(installer.name)||!(/setup.*\.exe$/i).test(installer.name)||
 !Number.isSafeInteger(installer.size)||installer.size<=0||installer.size>1073741824||
 !Number.isSafeInteger(installer.downloads)||installer.downloads<0)return null;
 const prefix='https://github.com/gs-applabs/'+repo+'/releases/';
 const exact=prefix+'download/'+r.tag+'/'+installer.name;
 if(installer.url!==exact||r.checksum!==exact+'.sha256'||r.release!==prefix+'tag/'+r.tag)return null;
 if(installer.sha256!==undefined&&(typeof installer.sha256!=='string'||!(/^[a-f0-9]{64}$/).test(installer.sha256)))return null;
 if(r.portable!==null&&r.portable!==undefined){
  const p=prefix+'download/'+r.tag+'/';
  if(typeof r.portable!=='string'||!r.portable.startsWith(p)||!(/^[A-Za-z0-9][A-Za-z0-9._-]*-portable\.zip$/i).test(r.portable.slice(p.length)))return null;
 }
 return r;
}
function bind(attr,fn){all('[data-'+attr+']').forEach(x=>{const r=releaseRecord(x.dataset[attr]);if(r){fn(x,r);return;}
 if(x.tagName==='A'){x.removeAttribute('href');x.hidden=true;}else{x.textContent='—';}})}
bind('version',(x,r)=>x.textContent=r.tag);bind('size',(x,r)=>x.textContent=(r.installer.size/1e6).toFixed(1)+' MB');bind('count',(x,r)=>x.textContent=r.installer.downloads);
bind('download',(x,r)=>x.href=r.installer.url);bind('checksum',(x,r)=>x.href=r.checksum);bind('release',(x,r)=>x.href=r.release);
all('[data-portable-wrap]').forEach(x=>x.hidden=!releaseRecord(x.dataset.portableWrap)?.portable);
bind('portable',(x,r)=>{if(r.portable)x.href=r.portable;else{x.removeAttribute('href');x.hidden=true;}});
const dlg=q('#lightbox');all('[data-image]').forEach(x=>x.addEventListener('click',()=>{q('#large-image').src=x.dataset.image;q('#large-image').alt=x.dataset.caption;q('#image-caption').textContent=x.dataset.caption;dlg.showModal()}));q('#close-lightbox').addEventListener('click',()=>dlg.close());dlg.addEventListener('click',e=>{if(e.target===dlg)dlg.close()});const nav=document.querySelector('header nav');if(nav){const a=document.createElement('a');a.href=new URL('features/',document.querySelector('script[src$="site.js"]').src).href;a.dataset.en='Features';a.dataset.el='Λειτουργίες';a.textContent='Features';if(location.pathname.endsWith('/features/')||location.pathname.endsWith('/features.html')||location.pathname.endsWith('/features/index.html'))a.setAttribute('aria-current','page');nav.prepend(a)}
/* Responsive navigation: progressively enhance existing links, never remove fallback navigation. */
const header=q('header.top'), mainNav=header?.querySelector('nav'), controls=header?.querySelector('.controls');
if(header&&mainNav&&controls){
 const compact=matchMedia('(max-width: 760px)');
 const toggle=document.createElement('button');toggle.type='button';toggle.className='mobile-menu-toggle';toggle.id='gs-mobile-nav';toggle.hidden=true;
 mainNav.id=mainNav.id||'gs-main-navigation';toggle.setAttribute('aria-controls',mainNav.id);toggle.setAttribute('aria-expanded','false');
 const glyph=document.createElement('span');glyph.className='menu-glyph';glyph.setAttribute('aria-hidden','true');glyph.textContent='☰';
 const label=document.createElement('span');label.dataset.en='Menu';label.dataset.el='Μενού';label.textContent='Menu';toggle.append(glyph,label);controls.append(toggle);
 function setMenu(open){const narrow=compact.matches;const visible=narrow&&open;toggle.hidden=!narrow;toggle.setAttribute('aria-expanded',String(visible));glyph.textContent=visible?'×':'☰';mainNav.hidden=narrow&&!visible;header.classList.toggle('menu-open',visible);}
 toggle.addEventListener('click',()=>setMenu(toggle.getAttribute('aria-expanded')!=='true'));
 mainNav.addEventListener('click',ev=>{if(compact.matches&&ev.target.closest('a')){setMenu(false);toggle.focus({preventScroll:true});}});
 document.addEventListener('keydown',ev=>{if(ev.key==='Escape'&&toggle.getAttribute('aria-expanded')==='true'){setMenu(false);toggle.focus();}});
 document.addEventListener('pointerdown',ev=>{if(toggle.getAttribute('aria-expanded')==='true'&&!header.contains(ev.target)){const restore=mainNav.contains(document.activeElement);setMenu(false);if(restore)toggle.focus({preventScroll:true});}});
 const resizeMenu=()=>{const wasInNav=mainNav.contains(document.activeElement),wasToggle=document.activeElement===toggle;setMenu(false);if(compact.matches&&wasInNav)toggle.focus({preventScroll:true});if(!compact.matches&&wasToggle)mainNav.querySelector('a')?.focus({preventScroll:true});};
 if(compact.addEventListener)compact.addEventListener('change',resizeMenu);else compact.addListener(resizeMenu);
 header.classList.add('mobile-nav-ready');setMenu(false);
}
for(const wrap of all('.table-wrap')){wrap.tabIndex=0;wrap.setAttribute('role','region');wrap.dataset.scrollRegion='true';}
apply();filter()})();
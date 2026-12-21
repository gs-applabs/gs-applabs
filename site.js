(()=>{'use strict';const q=s=>document.querySelector(s),all=s=>[...document.querySelectorAll(s)];const get=(k,f)=>{try{return localStorage.getItem(k)||f}catch{return f}};const set=(k,v)=>{try{localStorage.setItem(k,v)}catch{}};let lang=get('gs-lang',navigator.language.startsWith('el')?'el':'en');if(!['el','en'].includes(lang))lang='en';const systemTheme=matchMedia('(prefers-color-scheme: light)');let theme=get('gs-theme',systemTheme.matches?'light':'dark');systemTheme.addEventListener('change',()=>{if(!get('gs-theme','')){theme=systemTheme.matches?'light':'dark';apply()}});if(!['dark','light','glass'].includes(theme))theme='dark';const data=window.GS_RELEASES||{};function apply(){const root=document.documentElement;if(root.lang!==lang)root.lang=lang;if(root.dataset.theme!==theme)root.dataset.theme=theme;all('[data-en][data-el]').forEach(x=>{const value=x.dataset[lang];if(x.textContent!==value)x.textContent=value});q('#lang').textContent=lang==='en'?'EL':'EN';q('#theme').textContent={dark:'☀',light:'◇',glass:'☾'}[theme];q('#theme').title=(lang==='el'?'Θέμα: ':'Theme: ')+theme;q('#theme').setAttribute('aria-label',lang==='el'?'Αλλαγή θέματος εμφάνισης':'Change appearance theme');q('#lang').setAttribute('aria-label',lang==='el'?'Switch to English':'Αλλαγή στα ελληνικά');const menu=q('#gs-mobile-nav');if(menu)menu.setAttribute('aria-label',lang==='el'?'Μενού πλοήγησης':'Navigation menu');all('[data-scroll-region]').forEach(x=>x.setAttribute('aria-label',lang==='el'?'Πίνακας με οριζόντια κύλιση':'Horizontally scrollable table'));if(q('#search'))q('#search').placeholder=lang==='el'?'Αναζήτηση εφαρμογών':'Search applications';if(q('#updated'))q('#updated').textContent=(lang==='el'?'Τελευταία ενημέρωση καταλόγου: ':'Catalogue last refreshed: ')+(data.updated||'—');}q('#lang').addEventListener('click',()=>{lang=lang==='en'?'el':'en';set('gs-lang',lang);apply();filter()});q('#theme').addEventListener('click',()=>{theme=['dark','light','glass'][(['dark','light','glass'].indexOf(theme)+1)%3];set('gs-theme',theme);apply()});let cat='all';function filter(){let term=(q('#search')?.value||'').trim().toLocaleLowerCase();let shown=0;all('.appcard').forEach(x=>{const a=(window.GS_APPS||[]).find(a=>a.id===x.dataset.app);const hay=[a?.name,...(a?.en||[]),...(a?.el||[])].join(' ').toLocaleLowerCase();x.hidden=!(cat==='all'||x.dataset.category===cat)||!hay.includes(term);if(!x.hidden)shown++});if(q('#no-results'))q('#no-results').hidden=shown>0}q('#search')?.addEventListener('input',filter);all('[data-filter]').forEach(x=>x.addEventListener('click',()=>{cat=x.dataset.filter;all('[data-filter]').forEach(b=>b.setAttribute('aria-pressed',String(b===x)));filter()}));/* Exact catalogue identity: a malformed record must never substitute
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
/* Mirror links must bind to the exact approved GitHub digest and asset identity. */
function mirrorRecord(repo){const r=releaseRecord(repo),m=r?.mirror;if(!m||typeof m.project!=='string'||!/^[a-z0-9][a-z0-9-]{1,39}$/.test(m.project)||typeof m.path!=='string'||!m.path.split('/').every(p=>/^[A-Za-z0-9][A-Za-z0-9._-]*$/.test(p)&&p!=='.'&&p!=='..')||!m.path.endsWith('/'+r.tag+'/'+r.installer.name)&&m.path!==r.tag+'/'+r.installer.name||m.tag!==r.tag||m.sha256!==r.installer.sha256||!/^[a-f0-9]{64}$/.test(m.sha256||'')||m.bytes!==r.installer.size)return null;
const url='https://sourceforge.net/projects/'+m.project+'/files/'+m.path+'/download';return m.url===url?m:null;}

function bind(attr,fn){all('[data-'+attr+']').forEach(x=>{const r=releaseRecord(x.dataset[attr]);if(r){fn(x,r);return;}
 if(x.tagName==='A'){x.removeAttribute('href');x.hidden=true;}else{x.textContent='—';}})}
bind('version',(x,r)=>x.textContent=r.tag);bind('size',(x,r)=>x.textContent=(r.installer.size/1e6).toFixed(1)+' MB');bind('count',(x,r)=>x.textContent=r.installer.downloads);
bind('download',(x,r)=>x.href=r.installer.url);bind('checksum',(x,r)=>x.href=r.checksum);bind('release',(x,r)=>x.href=r.release);
all('[data-portable-wrap]').forEach(x=>x.hidden=!releaseRecord(x.dataset.portableWrap)?.portable);
bind('portable',(x,r)=>{if(r.portable)x.href=r.portable;else{x.removeAttribute('href');x.hidden=true;}});
const dlg=q('#lightbox');all('[data-image]').forEach(x=>x.addEventListener('click',()=>{q('#large-image').src=x.dataset.image;q('#large-image').alt=x.dataset.caption;q('#image-caption').textContent=x.dataset.caption;dlg.showModal()}));q('#close-lightbox').addEventListener('click',()=>dlg.close());dlg.addEventListener('click',e=>{if(e.target===dlg)dlg.close()});const nav=document.querySelector('header nav');if(nav&&!nav.querySelector('[data-static-features]')){const a=document.createElement('a');a.href=new URL('features/',document.querySelector('script[src$="site.js"]').src).href;a.dataset.en='Features';a.dataset.el='Λειτουργίες';a.textContent='Features';if(location.pathname.endsWith('/features/')||location.pathname.endsWith('/features.html')||location.pathname.endsWith('/features/index.html'))a.setAttribute('aria-current','page');nav.prepend(a)}
/* Skip links must move keyboard focus, not merely scroll a non-focusable main. */
const mainContent=q('main#main');if(mainContent){if(!mainContent.hasAttribute('tabindex'))mainContent.tabIndex=-1;for(const skip of all('a.skip[href="#main"]'))skip.addEventListener('click',()=>mainContent.focus({preventScroll:true}));}
/* Responsive navigation: progressively enhance existing links, never remove fallback navigation. */
const header=q('header.top'), mainNav=header?.querySelector('nav'), controls=header?.querySelector('.controls');
if(header&&mainNav&&controls){
 const compact=matchMedia('(max-width: 760px)');
 const toggle=q('#gs-mobile-nav')||document.createElement('button');toggle.type='button';toggle.className='mobile-menu-toggle';toggle.id='gs-mobile-nav';toggle.hidden=true;toggle.disabled=false;
 mainNav.id=mainNav.id||'gs-main-navigation';toggle.setAttribute('aria-controls',mainNav.id);toggle.setAttribute('aria-expanded','false');
 const glyph=toggle.querySelector('.menu-glyph')||document.createElement('span');glyph.className='menu-glyph';glyph.setAttribute('aria-hidden','true');glyph.textContent='☰';
 const label=toggle.querySelector('[data-en]')||document.createElement('span');label.dataset.en='Menu';label.dataset.el='Μενού';label.textContent='Menu';if(!glyph.isConnected)toggle.append(glyph);if(!label.isConnected)toggle.append(label);if(!toggle.isConnected)controls.append(toggle);
 function setMenu(open){const narrow=compact.matches;const visible=narrow&&open;toggle.hidden=!narrow;toggle.setAttribute('aria-expanded',String(visible));glyph.textContent=visible?'×':'☰';mainNav.hidden=narrow&&!visible;header.classList.toggle('menu-open',visible);}
 toggle.addEventListener('click',ev=>{const open=toggle.getAttribute('aria-expanded')!=='true';setMenu(open);if(open&&ev.detail===0)mainNav.querySelector('a[href],summary,button:not([disabled])')?.focus();});
 mainNav.addEventListener('click',ev=>{if(compact.matches&&ev.target.closest('a')){setMenu(false);toggle.focus({preventScroll:true});}});
 document.addEventListener('keydown',ev=>{if(ev.key==='Escape'&&toggle.getAttribute('aria-expanded')==='true'){const nested=mainNav.querySelector('details[open]');if(nested&&nested.contains(document.activeElement))return;setMenu(false);toggle.focus();}});
 document.addEventListener('pointerdown',ev=>{if(toggle.getAttribute('aria-expanded')==='true'&&!header.contains(ev.target)){const restore=mainNav.contains(document.activeElement);setMenu(false);if(restore)toggle.focus({preventScroll:true});}});
 const resizeMenu=()=>{const wasInNav=mainNav.contains(document.activeElement),wasToggle=document.activeElement===toggle;setMenu(false);if(compact.matches&&wasInNav)toggle.focus({preventScroll:true});if(!compact.matches&&wasToggle)mainNav.querySelector('a')?.focus({preventScroll:true});};
 if(compact.addEventListener)compact.addEventListener('change',resizeMenu);else compact.addListener(resizeMenu);
 header.classList.add('mobile-nav-ready');setMenu(false);
}
for(const wrap of all('.table-wrap')){wrap.tabIndex=0;wrap.setAttribute('role','region');wrap.dataset.scrollRegion='true';}

/* R4.1: local universal search, using the existing feature catalogue only on demand. */
const siteScript=document.querySelector('script[src$="site.js"]');
const siteBase=new URL('./',siteScript.src);
const localURL=path=>new URL(path,siteBase).href;
const langIndex=()=>document.documentElement.lang==='el'?1:0;
const make=(tag,txt,cls)=>{const n=document.createElement(tag);if(txt!==undefined)n.textContent=txt;if(cls)n.className=cls;return n};
const normSearch=v=>String(v||'').normalize('NFD').replace(/\p{M}/gu,'').toLowerCase().replace(/ς/g,'σ');
const searchNav=mainNav?.querySelector('[data-global-search]')||make('a','Search','site-search-link');searchNav.href=localURL('features/');searchNav.dataset.en='Search';searchNav.dataset.el='Αναζήτηση';searchNav.dataset.globalSearch='true';
if(mainNav&&!searchNav.isConnected)mainNav.prepend(searchNav);
const searchDialog=make('dialog',undefined,'universal-search');searchDialog.id='gs-universal-search';searchDialog.setAttribute('aria-labelledby','gs-search-title');
const searchHead=make('div',undefined,'universal-search-head'),searchTitle=make('h2','Search GS App Labs'),searchClose=make('button','×');
searchTitle.id='gs-search-title';searchTitle.dataset.en='Search GS App Labs';searchTitle.dataset.el='Αναζήτηση στο GS App Labs';searchClose.type='button';searchClose.className='search-close';searchHead.append(searchTitle,searchClose);
const searchInput=make('input');searchInput.type='search';searchInput.id='gs-search-query';searchInput.autocomplete='off';searchInput.maxLength=200;
const searchLabel=make('label','Applications, features, help and releases');searchLabel.htmlFor=searchInput.id;searchLabel.dataset.en='Applications, features, help and releases';searchLabel.dataset.el='Εφαρμογές, λειτουργίες, βοήθεια και εκδόσεις';
const searchStatus=make('p',undefined,'fine');searchStatus.setAttribute('role','status');
const searchResults=make('div',undefined,'universal-results');searchDialog.append(searchHead,searchLabel,searchInput,searchStatus,searchResults);document.body.append(searchDialog);
let featureLoad=null,searchOrigin=null,featureFailed=false;
function loadFeatures(){if(window.GS_PRODUCT_FEATURES)return Promise.resolve();if(featureLoad)return featureLoad;featureLoad=new Promise((resolve,reject)=>{const existing=all('script[src]').find(s=>s.src===localURL('product-features.js'));if(existing&&window.GS_PRODUCT_FEATURES){resolve();return}const script=make('script');script.src=localURL('product-features.js');script.onload=()=>window.GS_PRODUCT_FEATURES?resolve():reject(Error('catalogue missing'));script.onerror=()=>{script.remove();reject(Error('catalogue unavailable'))};document.head.append(script)}).catch(e=>{featureLoad=null;featureFailed=true;throw e});return featureLoad}
function searchRecords(){
 const apps=window.GS_APPS||[], features=window.GS_PRODUCT_FEATURES||{};
 const rows=apps.map(a=>({type:['Application','Εφαρμογή'],title:[a.name,a.name],desc:[a.en?.[1]||'',a.el?.[1]||''],path:a.id+'/',hay:[a.name,a.id,...(a.en||[]),...(a.el||[])].join(' ')}));
 if(features['opsis-ui'])rows.push({type:['Developer library','Βιβλιοθήκη ανάπτυξης'],title:['OPSIS.UI','OPSIS.UI'],desc:['Shared design library','Κοινή βιβλιοθήκη σχεδιασμού'],path:'opsis-ui/',hay:'OPSIS UI shared design library κοινή βιβλιοθήκη σχεδιασμού'});
 for(const [slug,a] of Object.entries(features))for(const f of a.features){const stage=f[10]==='preview-r41'?['R4.1 development preview','Προεπισκόπηση R4.1']:f[10]==='planned-r4'?['Roadmap objective','Στόχος Roadmap']:f[10]?['Development documentation','Τεκμηρίωση ανάπτυξης']:['Documented overview','Τεκμηριωμένη επισκόπηση'];rows.push({type:stage,title:[f[1],f[2]],desc:[a.name+' · '+f[3],a.name+' · '+f[4]],path:slug+'/#'+f[0],hay:[a.name,slug,...f.slice(0,9)].join(' ')})}
 for(const a of apps){const r=releaseRecord(a.repo);if(r)rows.push({type:['Published release','Δημοσιευμένη έκδοση'],title:[a.name+' '+r.tag,a.name+' '+r.tag],desc:['Official release and checksum','Επίσημη έκδοση και SHA-256'],path:a.id+'/',hay:a.name+' '+r.tag+' release download installer λήψη έκδοση εγκατάσταση'})}
 for(const [anchor,en,el] of [['faq','FAQ and support','Συχνές ερωτήσεις και υποστήριξη'],['security','Download verification and security','Επαλήθευση λήψεων και ασφάλεια'],['trust-center','Trust center','Κέντρο αξιοπιστίας'],['guided-support','Version-aware support','Υποστήριξη ανά έκδοση'],['privacy','Privacy','Απόρρητο'],['roadmap','Development roadmap','Πορεία ανάπτυξης']])rows.push({type:['Help','Βοήθεια'],title:[en,el],desc:['Support centre','Κέντρο υποστήριξης'],path:'support.html#'+anchor,hay:en+' '+el});
 return rows;
}
function renderUniversal(){const i=langIndex(),terms=normSearch(searchInput.value).trim().split(/\s+/).filter(Boolean);const rows=searchRecords();const hits=terms.length?rows.filter(r=>terms.every(t=>normSearch(r.hay).includes(t))):rows.filter(r=>r.type[0]==='Application'||r.type[0]==='Help');searchStatus.textContent=(i?hits.length+' αποτελέσματα':hits.length+' results')+(featureFailed?(i?' · Δεν φορτώθηκαν οι λειτουργίες':' · Feature catalogue unavailable'):'');searchResults.replaceChildren(...hits.slice(0,40).map(r=>{const a=make('a',undefined,'universal-result');a.href=localURL(r.path);a.append(make('small',r.type[i]),make('strong',r.title[i]),make('span',r.desc[i]));return a}));if(hits.length>40){const more=make('a',i?'Περισσότερες λειτουργίες →':'More features →','secondary');const u=new URL('features/',siteBase);u.searchParams.set('q',searchInput.value);more.href=u.href;searchResults.append(more)}}
function syncSearch(){const i=langIndex();searchClose.setAttribute('aria-label',i?'Κλείσιμο αναζήτησης':'Close search');searchInput.placeholder=i?'π.χ. φόντα, υπότιτλοι, Ε9':'e.g. wallpapers, subtitles, E9';renderUniversal()}
function openSearch(ev){if(typeof searchDialog.showModal!=='function')return;ev.preventDefault();if(searchDialog.open)return;searchOrigin=ev.currentTarget;featureFailed=false;syncSearch();searchDialog.showModal();searchInput.focus();loadFeatures().then(()=>{if(searchDialog.open)renderUniversal()}).catch(()=>{if(searchDialog.open)renderUniversal()})}
all('[data-global-search]').forEach(a=>a.addEventListener('click',openSearch));searchInput.addEventListener('input',renderUniversal);searchDialog.addEventListener('keydown',ev=>{if(ev.key==='Escape'){ev.preventDefault();ev.stopPropagation();searchDialog.close()}});searchClose.addEventListener('click',()=>searchDialog.close());searchDialog.addEventListener('click',ev=>{if(ev.target===searchDialog)searchDialog.close()});searchDialog.addEventListener('close',()=>{if(searchOrigin?.isConnected&&!searchOrigin.closest('[hidden]'))searchOrigin.focus({preventScroll:true});else q('#gs-mobile-nav')?.focus({preventScroll:true})});new MutationObserver(()=>{if(searchDialog.open)syncSearch()}).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});
/* Current location breadcrumb, generated from existing product routes. */
const rel=location.pathname.startsWith(siteBase.pathname)?location.pathname.slice(siteBase.pathname.length):'';
const slug=rel.split('/')[0].replace(/\.html$/,'');
const currentApp=(window.GS_APPS||[]).find(a=>a.id===slug);
const special={features:['Features','Λειτουργίες'],support:['Support','Υποστήριξη'],'opsis-ui':['OPSIS.UI','OPSIS.UI']};
const currentName=currentApp?[currentApp.name,currentApp.name]:special[slug];
if(currentName&&q('main')&&!q('.site-breadcrumb')){const crumb=make('nav',undefined,'shell site-breadcrumb');crumb.setAttribute('aria-label','Breadcrumb');const home=make('a','Home');home.href=localURL('index.html');home.dataset.en='Home';home.dataset.el='Αρχική';const separator=make('span','/');separator.setAttribute('aria-hidden','true');const cur=make('span',currentName[0]);cur.dataset.en=currentName[0];cur.dataset.el=currentName[1];cur.setAttribute('aria-current','page');crumb.append(home,separator,cur);q('main').before(crumb)}
/* Feature-first hero: real captured screens, no automatic video or fabricated logo. */
const heroSpot=q('#gs-hero-spotlight'),homeFeatures=all('.home-feature');
if(heroSpot&&homeFeatures.length){let active=0;const image=heroSpot.querySelector('img'),title=heroSpot.querySelector('.spot-title'),link=heroSpot.querySelector('.spot-link'),count=heroSpot.querySelector('.spot-count');
function showSpot(index){active=(index+homeFeatures.length)%homeFeatures.length;const source=homeFeatures[active],img=source.querySelector('img'),heading=source.querySelector('h3'),target=source.querySelector('.home-feature-media');if(!img||!heading||!target)return;if(image.src!==img.src)image.src=img.src;if(image.alt!==img.alt)image.alt=img.alt;title.textContent=heading.dataset[lang]||heading.textContent;const evidence=source.querySelector('.home-evidence'),spotEvidence=heroSpot.querySelector('.spot-evidence');if(evidence&&spotEvidence){spotEvidence.dataset.en=evidence.dataset.en;spotEvidence.dataset.el=evidence.dataset.el;spotEvidence.textContent=evidence.dataset[lang]||evidence.textContent;}link.href=target.href;count.textContent=(active+1)+' / '+homeFeatures.length;heroSpot.querySelectorAll('[data-spot-index]').forEach((b,i)=>b.setAttribute('aria-pressed',String(i===active)))}
const dots=heroSpot.querySelector('.spot-dots');const initialDots=[...dots.querySelectorAll('[data-spot-index]')];if(initialDots.length!==homeFeatures.length)dots.replaceChildren();homeFeatures.forEach((card,i)=>{const b=initialDots.length===homeFeatures.length?initialDots[i]:make('button',String(i+1));b.type='button';b.dataset.spotIndex=String(i);b.disabled=false;b.setAttribute('aria-label',card.querySelector('.eyebrow').textContent);b.addEventListener('click',()=>showSpot(i));if(!b.isConnected)dots.append(b)});const prev=heroSpot.querySelector('[data-spot-prev]'),next=heroSpot.querySelector('[data-spot-next]');prev.disabled=next.disabled=false;prev.addEventListener('click',()=>showSpot(active-1));next.addEventListener('click',()=>showSpot(active+1));new MutationObserver(()=>showSpot(active)).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});showSpot(0);heroSpot.hidden=false;}


/* Platform data derived from repository release documentation; never infer support from OS of visitor. */
const platformRules={
 Opsis:{tag:'v2.8.0.2511',windows:['Windows x64'],source:'https://github.com/gs-applabs/Opsis/blob/main/README.md',note:['The README links this exact installer; individual Windows versions are not certified here.','Το README παραπέμπει στον συγκεκριμένο εγκαταστάτη· δεν πιστοποιούνται εδώ επιμέρους εκδόσεις Windows.']},
 GearWin:{tag:'v7.0.0',windows:['Windows 11 x64'],source:'https://github.com/gs-applabs/GearWin/blob/v7.0.0/README.md'},
 OpsisMediaSuite:{tag:'v2.4.2',windows:['Windows 10 x64','Windows 11 x64'],source:'https://github.com/gs-applabs/OpsisMediaSuite/blob/v2.4.2/README.md'},
 OpsisNewsCrawler:{tag:'v0.30.0',windows:['Windows 11 (64-bit)'],source:'https://github.com/gs-applabs/OpsisNewsCrawler/blob/v0.30.0/README.md',note:['Windows 10 is untested according to the release README.','Τα Windows 10 δεν έχουν δοκιμαστεί σύμφωνα με το README της έκδοσης.']},
 Kombos:{tag:'v4.9.9',windows:['Windows 10 x64','Windows 11 x64'],source:'https://github.com/gs-applabs/Kombos/blob/v4.9.9/README.md'},
 'san-shmera':{tag:'v2.0.0',windows:['Windows 11'],source:'https://github.com/gs-applabs/san-shmera/blob/v2.0.0/README.md'},
 HELLENIKA:{windows:['Windows x64'],source:'https://github.com/gs-applabs/HELLENIKA/blob/main/README.md'},
 'Pagkosmia-Logotechnia-App':{windows:['Windows x64'],source:'https://github.com/gs-applabs/Pagkosmia-Logotechnia-App/blob/main/README.md'},
 EnfiaPro:{windows:['Windows 10 (19041+) x64','Windows 11 x64'],source:'https://github.com/gs-applabs/EnfiaPro/blob/main/README.md'},
 'Opsis.UI-public':{windows:[],source:'https://github.com/gs-applabs/Opsis.UI-public/blob/main/README.md',note:['Developer library; Windows .NET 11 SDK required for build. Not a standalone app installer.','Βιβλιοθήκη ανάπτυξης· απαιτεί .NET 11 SDK σε Windows για build. Δεν αποτελεί αυτόνομο εγκαταστάτη εφαρμογής.']}
};
const platformApps=[...(window.GS_APPS||[]),{id:'opsis-ui',repo:'Opsis.UI-public',name:'OPSIS.UI'}];
function bi(node,en,el){node.dataset.en=en;node.dataset.el=el;node.textContent=lang==='el'?el:en;return node;}
function platformRow(parent,name,record,repo){const row=make('div',undefined,'platform-download-row');row.append(make('strong',name));
 if(record){const btn=make('a',undefined,'primary');btn.href=record.installer.url;btn.dataset.platformDownload=repo;btn.textContent='GitHub · '+record.tag;row.append(btn);}
 else {const btn=make('button',undefined,'secondary');btn.type='button';btn.disabled=true;bi(btn,'Not available','Μη διαθέσιμο');row.append(btn);}
 parent.append(row);
}
function downloadPanel(app){const section=make('section',undefined,'gs-platform-downloads');section.dataset.platformRepo=app.repo;
 section.append(bi(make('h4'),'Download by operating system','Λήψεις ανά λειτουργικό'));
 const record=releaseRecord(app.repo),rule=platformRules[app.repo];
 const matched=record&&rule?.tag===record.tag?record:null;
 if(!record||matched)for(const platform of rule?.windows||[])platformRow(section,platform,matched,app.repo);
 if(record&&!matched)section.append(bi(make('p',undefined,'fine'),'A newer release is in the catalogue. Review its release notes for exact OS and architecture before downloading; platform labels are pending verification.','Νεότερη έκδοση στον κατάλογο. Έλεγξε τις σημειώσεις της για λειτουργικό και αρχιτεκτονική πριν από τη λήψη· εκκρεμεί επαλήθευση των απαιτήσεων.'));
 if(rule?.note&&(!record||matched))section.append(bi(make('p',undefined,'fine'),...rule.note));
 if(matched&&rule.windows.length===2)section.append(bi(make('p',undefined,'fine'),'Both listed Windows versions use the same published installer.','Οι δύο αναφερόμενες εκδόσεις Windows χρησιμοποιούν τον ίδιο δημοσιευμένο εγκαταστάτη.'));
 if(app.id!=='opsis-ui'){const linux=make('div',undefined,'platform-download-row linux-roadmap');linux.append(make('strong','Linux'));const status=make('button',undefined,'secondary');status.type='button';status.disabled=true;bi(status,'Roadmap · no verified installer','Roadmap · χωρίς επαληθευμένο installer');linux.append(status);section.append(linux);section.append(bi(make('p',undefined,'fine'),'Linux distribution compatibility is a development objective. Supported distributions, architectures and packages will be listed only after repository and release verification.','Η συμβατότητα με διανομές Linux είναι στόχος ανάπτυξης. Οι υποστηριζόμενες διανομές, αρχιτεκτονικές και τα πακέτα θα εμφανίζονται μετά την επαλήθευση αποθετηρίου και έκδοσης.'));}
 if(rule?.source&&(!record||matched)){const evidence=make('a',undefined,'fine');evidence.href=rule.source;bi(evidence,'Platform requirements · repository documentation','Απαιτήσεις πλατφόρμας · τεκμηρίωση αποθετηρίου');section.append(evidence);}

 if(record){const actions=make('div',undefined,'platform-download-actions');const checksum=make('a','SHA-256');checksum.href=record.checksum;const notes=make('a');notes.href=record.release;bi(notes,'Release notes','Σημειώσεις έκδοσης');actions.append(checksum,notes);if(record.portable){const portable=make('a');portable.href=record.portable;bi(portable,'Windows portable','Windows portable');actions.append(portable)}section.append(actions);}
 else section.append(bi(make('p',undefined,'fine'),'No approved public installer in the current catalogue.','Δεν υπάρχει εγκεκριμένος δημόσιος εγκαταστάτης στον τρέχοντα κατάλογο.'));
 const admittedMirror=mirrorRecord(app.repo);if(admittedMirror){const mirror=make('a',undefined,'secondary platform-mirror');mirror.href=admittedMirror.url;bi(mirror,'Download · SourceForge','Λήψη · SourceForge');section.append(mirror);}else{const mirror=make('button',undefined,'secondary platform-mirror');mirror.type='button';mirror.disabled=true;bi(mirror,'SourceForge · not configured','SourceForge · δεν έχει συνδεθεί');section.append(mirror);}
 return section;
}
for(const card of all('.appcard')){const app=platformApps.find(a=>a.id===card.dataset.app);const body=card.querySelector('.card-body');if(app&&body&&!body.querySelector('.gs-platform-downloads'))body.append(downloadPanel(app));}
const productSlug=q('[data-product-tour]')?.dataset.productTour;
const productApp=platformApps.find(a=>a.id===productSlug);
const installPanel=q('.install-panel');if(productApp&&installPanel)installPanel.append(downloadPanel(productApp));


/* Unified download centre: only the current catalogue and documented platform rules. */
const centre=q('#gs-download-grid');
if(centre){const filters=q('#gs-download-filters'),summary=q('#gs-download-summary');let mode='all';
const choices=[['all','All applications','Όλες οι εφαρμογές'],['windows','Windows downloads','Λήψεις Windows'],['linux','Linux roadmap','Linux · Roadmap'],['pending','Awaiting installer','Αναμονή installer']];
for(const [id,en,el] of choices){const btn=bi(make('button'),en,el);btn.type='button';btn.dataset.downloadFilter=id;btn.setAttribute('aria-pressed',String(id===mode));filters.append(btn);}
for(const a of all('[data-platform-download]')){const r=releaseRecord(a.dataset.platformDownload);if(!r||a.href!==r.installer.url){a.removeAttribute('href');a.hidden=true}}for(const a of all('a.platform-mirror')){const r=mirrorRecord(a.closest('[data-platform-repo]')?.dataset.platformRepo);if(!r||a.href!==r.url){a.removeAttribute('href');a.hidden=true}}
const cachedCards=new Map([...centre.querySelectorAll('.download-product')].map(card=>[card.dataset.downloadProduct,card]));
function createDownloadCard(app){const card=make('article',undefined,'download-product');card.dataset.downloadProduct=app.id;const r=releaseRecord(app.repo);const head=make('h3',app.name);const status=r?make('p',r.tag+' · '+(r.installer.size/1e6).toFixed(1)+' MB','fine'):bi(make('p',undefined,'fine'),'Development · no approved installer','Ανάπτυξη · χωρίς εγκεκριμένο installer');const detail=downloadPanel(app);const link=bi(make('a',undefined,'secondary'),'Product details','Σελίδα εφαρμογής');link.href=localURL(app.id+'/');card.append(head,status,detail,link);return card;}
function renderCentre(){const cards=platformApps.filter(a=>a.id!=='opsis-ui').filter(a=>mode==='all'||mode==='linux'||(mode==='windows'&&!!releaseRecord(a.repo))||(mode==='pending'&&!releaseRecord(a.repo)));
const nodes=cards.map(app=>{let card=cachedCards.get(app.id);if(!card){card=createDownloadCard(app);cachedCards.set(app.id,card)}for(const row of card.querySelectorAll('.platform-download-row:not(.linux-roadmap),.platform-download-actions,.platform-mirror'))row.hidden=mode==='linux';for(const el of card.querySelectorAll('[data-en][data-el]')){const t=el.dataset[lang];if(el.textContent!==t)el.textContent=t}return card});
if(nodes.length!==centre.children.length||nodes.some((card,i)=>centre.children[i]!==card))centre.replaceChildren(...nodes);summary.textContent=lang==='el'?cards.length+' εφαρμογές':cards.length+' applications';}
filters.addEventListener('click',ev=>{const btn=ev.target.closest('[data-download-filter]');if(!btn)return;mode=btn.dataset.downloadFilter;filters.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',String(x===btn)));renderCentre()});new MutationObserver(()=>{const n=centre.querySelectorAll('.download-product').length;summary.textContent=lang==='el'?n+' εφαρμογές':n+' applications';}).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});renderCentre();}


/* Product directory, support discovery, and explicit media preference. */
if(mainNav){const group=mainNav.querySelector('.site-product-menu')||make('details',undefined,'site-product-menu');const title=group.querySelector('summary')||bi(make('summary'),'Products','Προϊόντα');const grid=group.querySelector('.product-menu-grid')||make('div',undefined,'product-menu-grid');if(!group.isConnected){for(const app of platformApps){const a=make('a',app.name);a.href=localURL(app.id+'/');grid.append(a);}group.append(title,grid);mainNav.append(group);}document.addEventListener('keydown',ev=>{if(ev.key==='Escape'&&group.open){group.open=false;if(!group.closest('[hidden]'))title.focus()}});document.addEventListener('pointerdown',ev=>{if(group.open&&!group.contains(ev.target))group.open=false});grid.addEventListener('click',()=>group.open=false);}
const faq=q('#faq');
if(faq){const entries=[...faq.querySelectorAll('details')],label=bi(make('label'),'Search frequently asked questions','Αναζήτηση συχνών ερωτήσεων'),input=make('input'),status=make('p',undefined,'fine'),tools=make('div',undefined,'faq-tools');input.type='search';input.id='gs-faq-search';input.maxLength=200;label.htmlFor=input.id;status.setAttribute('role','status');tools.append(label,input,status);faq.querySelector('h2').after(tools);function filterFaq(){const words=normSearch(input.value).trim().split(/\s+/).filter(Boolean);let n=0;for(const item of entries){const hay=normSearch([...item.querySelectorAll('[data-en][data-el]')].map(x=>x.dataset.en+' '+x.dataset.el).join(' '));item.hidden=!words.every(x=>hay.includes(x));if(!item.hidden)n++;}status.textContent=lang==='el'?n+' ερωτήσεις':n+' questions';input.placeholder=lang==='el'?'π.χ. εγκατάσταση, ασφάλεια':'e.g. installation, security'}input.addEventListener('input',filterFaq);new MutationObserver(filterFaq).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});filterFaq();}
const preference=q('#gs-data-saver')||make('button',undefined,'media-preference');preference.disabled=false;preference.type='button';preference.id='gs-data-saver';
let saveData=get('gs-data-saver',navigator.connection?.saveData?'yes':'no')==='yes';
function applyMediaPreference(){document.documentElement.dataset.dataSaver=saveData?'on':'off';preference.setAttribute('aria-pressed',String(saveData));preference.textContent=saveData?'◉':'◌';preference.setAttribute('aria-label',lang==='el'?'Εξοικονόμηση δεδομένων':'Data saver');preference.title=(lang==='el'?'Εξοικονόμηση δεδομένων: ':'Data saver: ')+(saveData?(lang==='el'?'ενεργή':'on'):(lang==='el'?'ανενεργή':'off'));}
if(controls){if(!preference.isConnected)controls.insertBefore(preference,q('#gs-mobile-nav')||null);preference.addEventListener('click',()=>{saveData=!saveData;set('gs-data-saver',saveData?'yes':'no');applyMediaPreference()});new MutationObserver(applyMediaPreference).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});applyMediaPreference();}


/* Offline documentation is opt-in. Never cache release files or current catalogue JS. */
if(!q('link[rel=manifest]')){const manifestLink=make('link');manifestLink.rel='manifest';manifestLink.href=localURL('site.webmanifest');document.head.append(manifestLink);}
const offlineHost=q('#gs-offline-docs');
if(offlineHost){const toggle=q('#gs-offline-enable'),status=q('#gs-offline-status'),available='serviceWorker' in navigator&&window.isSecureContext;
const workerURL=localURL('site-worker.js'),scope=siteBase.href;
function msg(en,el){status.textContent=lang==='el'?el:en}
function ours(reg){return reg?.scope===scope&&[reg.active,reg.waiting,reg.installing].some(w=>w?.scriptURL===workerURL)}
let watchedWorker=null;
async function updateOffline(){if(!available){toggle.disabled=true;msg('Offline mode requires HTTPS and browser support. You can still save the manual.','Η offline λειτουργία χρειάζεται HTTPS και υποστήριξη browser. Μπορείς να αποθηκεύσεις το εγχειρίδιο.');return}try{const reg=await navigator.serviceWorker.getRegistration(scope);const on=ours(reg),ready=on&&reg.active?.state==='activated';toggle.setAttribute('aria-pressed',String(!!on));bi(toggle,on?'Disable offline fallback':'Enable offline fallback',on?'Απενεργοποίηση offline πρόσβασης':'Ενεργοποίηση offline πρόσβασης');if(ready)msg('Offline manual ready. Downloads always require an online connection.','Το offline εγχειρίδιο είναι έτοιμο. Οι λήψεις απαιτούν σύνδεση.');else if(on){msg('Preparing offline manual…','Προετοιμασία offline εγχειριδίου…');const worker=reg.installing||reg.waiting||reg.active;if(worker&&worker!==watchedWorker){watchedWorker=worker;worker.addEventListener('statechange',updateOffline);}}else if(reg){msg('Another service worker controls this scope; it will not be replaced.','Υπάρχει άλλος service worker· δεν θα αντικατασταθεί.');}else msg('Offline fallback is optional.','Η offline πρόσβαση είναι προαιρετική.');}catch{msg('Offline registration unavailable.','Η εγγραφή offline δεν είναι διαθέσιμη.')}}
toggle.addEventListener('click',async()=>{if(!available)return;toggle.disabled=true;try{const reg=await navigator.serviceWorker.getRegistration(scope);if(ours(reg)){await reg.unregister();const prefix='gs-offline-guide:'+new URL(scope).pathname+':';for(const name of await caches.keys())if(name.startsWith(prefix))await caches.delete(name);toggle.setAttribute('aria-pressed','false');bi(toggle,'Enable offline fallback','Ενεργοποίηση offline πρόσβασης');msg('Offline cache cleared. Reload to end the existing worker session.','Η offline cache διαγράφηκε. Ανανέωσε τη σελίδα για τερματισμό της υπάρχουσας συνεδρίας.');}else if(reg){msg('Another service worker controls this scope; it was not replaced.','Υπάρχει άλλος service worker· δεν αντικαταστάθηκε.');}else{await navigator.serviceWorker.register(workerURL,{scope});await updateOffline();}}catch{msg('Offline setup failed. The saved manual remains available.','Η ρύθμιση offline απέτυχε. Το εγχειρίδιο παραμένει διαθέσιμο.');}finally{toggle.disabled=false;}});

new MutationObserver(updateOffline).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});updateOffline();}


/* User-selected compatibility, not hardware detection; current release timeline. */
if(centre){const parent=centre.parentElement;
const compatibility=make('section',undefined,'compatibility-panel');compatibility.id='gs-compatibility';
const appLabel=bi(make('label'),'Application','Εφαρμογή'),appSelect=make('select'),osLabel=bi(make('label'),'Operating system / architecture','Λειτουργικό / αρχιτεκτονική'),osSelect=make('select'),result=make('div',undefined,'compatibility-result');
appSelect.id='gs-compat-app';osSelect.id='gs-compat-os';appLabel.htmlFor=appSelect.id;osLabel.htmlFor=osSelect.id;result.setAttribute('role','status');
for(const a of platformApps.filter(a=>a.id!=='opsis-ui')){const opt=make('option',a.name);opt.value=a.id;appSelect.append(opt);}
function showCompat(){const a=platformApps.find(a=>a.id===appSelect.value),rule=platformRules[a.repo],r=releaseRecord(a.repo),choice=osSelect.value;const langNow=lang==='el';let en,el;result.replaceChildren();
if(choice==='Linux'){en='Roadmap: a verified Linux package is not yet listed.';el='Roadmap: δεν εμφανίζεται ακόμη επαληθευμένο πακέτο Linux.'}
else if(!r){en='Documented target platform; no approved installer in the catalogue.';el='Τεκμηριωμένη πλατφόρμα-στόχος· δεν υπάρχει εγκεκριμένος installer στον κατάλογο.'}
else if(rule?.tag!==r.tag){en='Review this release: its operating-system requirements have not been matched to the catalogue tag.';el='Έλεγξε τη συγκεκριμένη έκδοση: οι απαιτήσεις λειτουργικού δεν έχουν αντιστοιχιστεί στο tag του καταλόγου.'}
else{en='The repository documents this platform for the catalogue release. This is not a hardware or installation test.';el='Το αποθετήριο τεκμηριώνει αυτή την πλατφόρμα για την έκδοση του καταλόγου. Δεν αποτελεί δοκιμή υλικού ή εγκατάστασης.';}
result.append(make('p',langNow?el:en));if(r&&choice!=='Linux'&&rule?.tag===r.tag){const link=bi(make('a',undefined,'primary'),'Download · '+r.tag,'Λήψη · '+r.tag);link.href=r.installer.url;result.append(link)}if(rule?.source&&(!r||rule.tag===r.tag)){const evidence=bi(make('a',undefined,'fine'),'Repository requirements','Απαιτήσεις αποθετηρίου');evidence.href=rule.source;result.append(evidence);}}
function fillOS(){const a=platformApps.find(a=>a.id===appSelect.value),rule=platformRules[a.repo],r=releaseRecord(a.repo);const old=osSelect.value;const values=[...((!r||rule?.tag===r.tag)?(rule?.windows||[]):[]),'Linux'];osSelect.replaceChildren(...values.map(v=>{const o=make('option',v);o.value=v;return o}));if(values.includes(old))osSelect.value=old;showCompat();}
compatibility.append(bi(make('h3'),'Compatibility guide','Οδηγός συμβατότητας'),bi(make('p',undefined,'fine'),'Select a documented platform. No automatic hardware detection.','Επίλεξε τεκμηριωμένη πλατφόρμα. Δεν γίνεται αυτόματη ανίχνευση υλικού.'),appLabel,appSelect,osLabel,osSelect,result);parent.before(compatibility);appSelect.addEventListener('change',fillOS);osSelect.addEventListener('change',showCompat);new MutationObserver(showCompat).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});fillOS();
const timeline=make('section',undefined,'release-timeline');timeline.id='gs-release-timeline';timeline.append(bi(make('h3'),'Published release overview','Επισκόπηση δημοσιευμένων εκδόσεων'),bi(make('p',undefined,'fine'),'The current catalogue snapshot, not a complete release history.','Το τρέχον στιγμιότυπο του καταλόγου, όχι πλήρες ιστορικό εκδόσεων.'));
const entries=platformApps.map(a=>[a,releaseRecord(a.repo)]).filter(([,r])=>r).sort((a,b)=>String(b[1].date).localeCompare(String(a[1].date)));
for(const [a,r] of entries){const row=make('div',undefined,'release-timeline-row'),date=make('time',r.date||'—');if(/^\d{4}-\d{2}-\d{2}$/.test(r.date||''))date.dateTime=r.date;const label=make('strong',a.name+' · '+r.tag),link=bi(make('a'),'Release notes','Σημειώσεις έκδοσης');link.href=r.release;const history=bi(make('a'),'All releases','Όλες οι εκδόσεις');history.href='https://github.com/gs-applabs/'+a.repo+'/releases';row.append(date,label,link,history);timeline.append(row);}parent.after(timeline);
}


/* User-initiated cinematic spotlight, reusing the existing generated clip registry. */
if(heroSpot){const film=q('#gs-spot-film'),video=film?.querySelector('video'),play=q('#gs-spot-play'),close=q('#gs-spot-close'),status=q('#gs-spot-status'),link=heroSpot.querySelector('.spot-link');let token=0;
if(film&&video&&play&&close&&status&&link){play.disabled=false;
function stopFilm(){token++;video.pause();video.removeAttribute('src');video.load();film.hidden=true;link.hidden=false;close.hidden=true;play.hidden=false;status.textContent='';}
async function startFilm(){const n=++token;const target=new URL(link.href),route=target.pathname.startsWith(siteBase.pathname)?target.pathname.slice(siteBase.pathname.length):'',slug=route.replace(/\/$/,''),id=target.hash.slice(1);
if(!/^[a-z0-9-]+$/.test(slug)||! /^[a-z0-9-]+$/.test(id))return;
status.textContent=lang==='el'?'Φόρτωση παρουσίασης…':'Loading preview…';
try{await loadFeatures();if(n!==token)return;const f=window.GS_PRODUCT_FEATURES?.[slug]?.features.find(f=>f[0]===id);if(!f)throw Error('unknown feature');const stem=localURL('assets/feature-demos/'+slug+'/'+id);const formats=[['.webm','video/webm; codecs="vp8"'],['.mp4','video/mp4; codecs="avc1.42E01F"']];let url;for(const [ext,mime] of formats){if(!video.canPlayType(mime))continue;const candidate=stem+ext,response=await fetch(candidate,{method:'HEAD'});if(n!==token)return;if(response.ok&&response.headers.get('content-type')?.includes('video')){url=candidate;break}}if(!url)throw Error('clip unavailable');video.src=url;video.setAttribute('aria-label',lang==='el'?f[2]:f[1]);film.hidden=false;link.hidden=true;close.hidden=false;play.hidden=true;status.textContent='';await video.play();if(n!==token)return;close.focus({preventScroll:true});}catch{if(n!==token)return;stopFilm();status.textContent=lang==='el'?'Το βίντεο δεν είναι διαθέσιμο· χρησιμοποίησε τον οπτικό οδηγό.':'Preview unavailable; use the visual guide.';}}
play.addEventListener('click',startFilm);close.addEventListener('click',()=>{stopFilm();play.focus({preventScroll:true})});video.addEventListener('error',()=>{if(!film.hidden){stopFilm();status.textContent=lang==='el'?'Το βίντεο δεν υποστηρίζεται.':'Video unavailable in this browser.';}});
heroSpot.querySelector('.spot-bar').addEventListener('click',ev=>{if(ev.target.closest('button'))stopFilm()});document.addEventListener('visibilitychange',()=>{if(document.hidden)stopFilm()});if('IntersectionObserver' in window)new IntersectionObserver(entries=>{if(entries.every(e=>!e.isIntersecting)&&!film.hidden)stopFilm()}).observe(heroSpot);
}}


/* Shared accessible names for legacy icon-only controls. */
function syncAccessibleNames(){const el=lang==='el';const hero=q('.hero-art[role=group]');if(hero)hero.setAttribute('aria-label',el?'Εφαρμογές GS App Labs':'GS App Labs applications');const labels=[['#close-lightbox','Close image','Κλείσιμο εικόνας'],['[data-spot-prev]','Previous preview','Προηγούμενη προεπισκόπηση'],['[data-spot-next]','Next preview','Επόμενη προεπισκόπηση'],['#search','Search applications','Αναζήτηση εφαρμογών']];for(const [selector,en,gr] of labels){const node=q(selector);if(node)node.setAttribute('aria-label',el?gr:en)}const lightbox=q('#lightbox');if(lightbox)lightbox.setAttribute('aria-label',el?'Μεγέθυνση εικόνας':'Image viewer');const nav=q('header nav');if(nav)nav.setAttribute('aria-label',el?'Κύρια πλοήγηση':'Main navigation');const crumb=q('.site-breadcrumb');if(crumb)crumb.setAttribute('aria-label',el?'Διαδρομή πλοήγησης':'Breadcrumb');const filterGroup=q('#gs-download-filters');if(filterGroup)filterGroup.setAttribute('aria-label',el?'Φίλτρα λήψεων':'Download filters');}
new MutationObserver(syncAccessibleNames).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});syncAccessibleNames();


/* R5 WEB-02: extend the existing support page and catalogue owner.
   All export values are allowlisted selections; no device read or upload. */
const supportBuilder=q('#gs-support-builder');
if(supportBuilder){
 const appSelect=q('#gs-support-app'),version=q('#gs-support-version'),os=q('#gs-support-os'),issue=q('#gs-support-issue'),advice=q('#gs-support-advice'),steps=q('#gs-support-steps'),links=q('#gs-support-links'),preview=q('#gs-support-preview'),consent=q('#gs-support-consent'),save=q('#gs-support-save'),status=q('#gs-support-status');
 const text=(en,el)=>lang==='el'?el:en;
 const checklists={
 install:[['Read the requirements and notes for the exact release.','Διάβασε τις απαιτήσεις και τις σημειώσεις της συγκεκριμένης έκδοσης.'],['Compare the installer SHA-256 with its official checksum file. Do not bypass security warnings.','Σύγκρινε το SHA-256 του installer με το επίσημο αρχείο checksum. Μην παρακάμπτεις προειδοποιήσεις ασφαλείας.'],['Keep existing data and settings backed up; do not remove them to troubleshoot.','Διατήρησε αντίγραφα δεδομένων και ρυθμίσεων· μην τα διαγράφεις για τη διάγνωση.']],
 startup:[['Check documented runtime requirements for the exact build.','Έλεγξε τις τεκμηριωμένες απαιτήσεις runtime της συγκεκριμένης έκδοσης.'],['Close the application normally and retry once. Do not stop unrelated processes.','Κλείσε κανονικά την εφαρμογή και δοκίμασε μία φορά. Μην τερματίζεις άσχετες διεργασίες.'],['Keep your configuration and backup; consult the app guide before repairs.','Διατήρησε ρυθμίσεις και αντίγραφα· συμβουλέψου τον οδηγό πριν από επισκευές.']],
 feature:[['Check whether the feature is described for your exact release or only in development.','Έλεγξε εάν η λειτουργία τεκμηριώνεται για τη συγκεκριμένη έκδοση ή μόνο στην ανάπτυξη.'],['Repeat the operation with a non-sensitive sample, without overwriting originals.','Επανάλαβε με μη ευαίσθητο δείγμα, χωρίς αντικατάσταση πρωτοτύπων.']],
 accessibility:[['Try the application’s documented theme and display settings without changing unrelated system settings.','Δοκίμασε τις τεκμηριωμένες ρυθμίσεις θέματος και εμφάνισης, χωρίς αλλαγές σε άσχετες ρυθμίσεις συστήματος.'],['Use a non-sensitive sample to check keyboard navigation and readable text.','Χρησιμοποίησε μη ευαίσθητο δείγμα για έλεγχο πληκτρολογίου και ευανάγνωστου κειμένου.']]
 };
 for(const app of platformApps){const option=make('option',app.name);option.value=app.id;appSelect.append(option);}
 function current(){return platformApps.find(a=>a.id===appSelect.value);}
 function updateVersions(){version.replaceChildren();const r=releaseRecord(current()?.repo);const unknown=bi(make('option'),'Other / unknown version','Άλλη / άγνωστη έκδοση');unknown.value='unknown';version.append(unknown);if(r){const exact=make('option',r.tag);exact.value=r.tag;version.append(exact)}version.value='unknown';}
 function report(){const app=current(),r=app&&releaseRecord(app.repo);
  if(!app||!Object.hasOwn(checklists,issue.value)||!['unknown','win10','win11','linux'].includes(os.value)||!(version.value==='unknown'||r&&version.value===r.tag))return null;
  const exact=!!r&&r.tag===version.value,rule=platformRules[app.repo];
  return {schema:1,kind:'user-selected-support-checklist',product:app.id,version:exact?r.tag:null,version_source:'user-selection',os:os.value,issue:issue.value,catalogue_snapshot:typeof data.updated==='string'&&/^\d{4}-\d{2}-\d{2}$/.test(data.updated)?data.updated:null,release:exact?{tag:r.tag,notes:r.release,checksum_file:r.checksum,sha256:r.installer.sha256||null}:null,platform_requirements:exact&&rule?.tag===r.tag?[...rule.windows]:[],device_inspected:false,logs_collected:false};
 }
 function renderSupport(){const item=report(),app=current();consent.checked=false;save.disabled=true;status.textContent='';links.replaceChildren();steps.replaceChildren();
  preview.textContent=item?JSON.stringify(item,null,2):'{}';preview.setAttribute('aria-label',text('Local report preview','Προεπισκόπηση τοπικής αναφοράς'));
  if(!item){advice.textContent=text('Invalid selection. Reset to continue.','Μη έγκυρη επιλογή. Κάνε επαναφορά.');return}
  const exact=!!item.release,rule=platformRules[app.repo];
  const windowsMatch=exact&&rule?.tag===item.version&&rule.windows.some(w=>item.os==='win11'?w.startsWith('Windows 11'):item.os==='win10'?w.startsWith('Windows 10'):false);
  advice.textContent=!exact?text('Version not matched to the published catalogue. No release-specific compatibility or checksum is asserted.','Η έκδοση δεν αντιστοιχεί στον δημοσιευμένο κατάλογο. Δεν επιβεβαιώνεται συμβατότητα ή checksum συγκεκριμένης έκδοσης.'):item.os==='linux'?text('No verified Linux installer is listed. Do not use a Windows installer as evidence of Linux support.','Δεν καταγράφεται επαληθευμένος Linux installer. Η έκδοση Windows δεν αποτελεί απόδειξη υποστήριξης Linux.'):windowsMatch?text('Selected version and OS match the documented catalogue requirements; this is not a device compatibility test.','Η έκδοση και το OS συμφωνούν με τις τεκμηριωμένες απαιτήσεις του καταλόγου· δεν αποτελεί έλεγχο συμβατότητας συσκευής.'):text('Exact OS compatibility not established by this catalogue. Check the release notes.','Η ακριβής συμβατότητα OS δεν τεκμηριώνεται από τον κατάλογο. Έλεγξε τις σημειώσεις έκδοσης.');
  for(const [en,el] of checklists[item.issue])steps.append(bi(make('li'),en,el));
  const guide=bi(make('a',undefined,'secondary'),'Product guide','Οδηγός εφαρμογής');guide.href=localURL(app.id+'/');links.append(guide);
  if(exact){const release=bi(make('a',undefined,'secondary'),'Exact release notes','Σημειώσεις συγκεκριμένης έκδοσης');release.href=item.release.notes;const checksum=bi(make('a',undefined,'secondary'),'Official checksum file','Επίσημο αρχείο checksum');checksum.href=item.release.checksum_file;links.append(release,checksum);}
 }
 appSelect.addEventListener('change',()=>{updateVersions();renderSupport()});for(const control of [version,os,issue])control.addEventListener('change',renderSupport);
 consent.addEventListener('change',()=>{save.disabled=!consent.checked||!report()});
 save.addEventListener('click',()=>{const item=report();if(!consent.checked||!item||JSON.stringify(item,null,2)!==preview.textContent)return;const url=URL.createObjectURL(new Blob([JSON.stringify(item,null,2)+'\n'],{type:'application/json'}));const a=make('a');a.href=url;a.download='gs-support-'+item.product+'.json';document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),1000);status.textContent=text('Local report saved; nothing uploaded.','Η αναφορά αποθηκεύτηκε τοπικά· δεν έγινε αποστολή.');consent.checked=false;save.disabled=true;});
 q('#gs-support-reset').addEventListener('click',()=>{appSelect.selectedIndex=0;os.value='unknown';issue.value='install';updateVersions();renderSupport();appSelect.focus();});
 new MutationObserver(renderSupport).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});updateVersions();renderSupport();supportBuilder.hidden=false;
}

apply();filter()})();
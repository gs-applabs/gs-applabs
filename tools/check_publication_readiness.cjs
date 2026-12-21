/* Publication readiness: verified artifact remains downloadable even if a quality gate fails.
 * All measurements are local lab results, not full WCAG or field certification. */
'use strict';
const CASES=[['home','mobile'],['home','desktop'],['features','mobile'],['features','desktop']];
const CATEGORIES=['performance','accessibility','best-practices','seo'];
const ROUTES=['/','features/','support.html','showcase.html','opsis/','gearwin/','media/','crawler/','kombos/','chronikologio/','hellenika/','world-literature/','enfia/','opsis-ui/'];
const EXPECTED_AXE=new Set([...ROUTES.map(r=>[r,1440]),['/',390],['gearwin/',390]].flatMap(([r,w])=>['dark','light','glass'].map(t=>[r,w,t].join('|'))));
// Exact historical samples retained independently from the generated reports.
const CONTRAST_BASELINE=[["gearwin/",1440,"dark","div[data-clip=\"gearwin/security.webm\"] > .demo-frame:nth-child(1) > .step-index",6213,4.341],["gearwin/",1440,"dark","div[data-clip=\"gearwin/backup.webm\"] > .demo-frame:nth-child(1) > .step-index",12276,4.406],["gearwin/",1440,"glass","#cleanup > .feature-visual > .workflow-strip > div:nth-child(1) > span",6213,4.46],["gearwin/",1440,"glass","div[data-clip=\"gearwin/security.webm\"] > .demo-frame:nth-child(1) > .step-index",6213,3.669],["gearwin/",1440,"glass","div[data-clip=\"gearwin/backup.webm\"] > .demo-frame:nth-child(1) > .step-index",12276,3.818],["media/",1440,"glass","div[data-clip=\"media/video.webm\"] > .demo-frame:nth-child(1) > .step-index",5746,4.257],["kombos/",1440,"glass","div[data-clip=\"kombos/projects.webm\"] > .demo-frame:nth-child(1) > .step-index",5199,4.296],["hellenika/",1440,"glass","div[data-clip=\"hellenika/r41-design.webm\"] > .demo-frame:nth-child(1) > .step-index",12490,4.455],["world-literature/",1440,"glass","#r41-design > .feature-visual > .feature-demo[data-demo=\"\"] > .demo-frame:nth-child(1) > .step-index",10054,4.377],["enfia/",1440,"glass","div[data-clip=\"enfia/inheritance.webm\"] > .demo-frame:nth-child(1) > .step-index",4454,4.177],["enfia/",1440,"glass","div[data-clip=\"enfia/historical-rules.webm\"] > .demo-frame:nth-child(1) > .step-index",9058,4.356],["opsis-ui/",1440,"glass","div[data-clip=\"opsis-ui/themes.webm\"] > .demo-frame:nth-child(1) > .step-index",2838,4.356],["opsis-ui/",1440,"glass","div[data-clip=\"opsis-ui/consumer-parity.webm\"] > .demo-frame:nth-child(1) > .step-index",5824,4.494],["gearwin/",390,"dark","div[data-clip=\"gearwin/gaming.webm\"] > .demo-frame:nth-child(1) > .step-index",9738,4.291],["gearwin/",390,"glass","#gaming > .feature-copy > .feature-num",9738,4.484],["gearwin/",390,"glass","div[data-clip=\"gearwin/gaming.webm\"] > .demo-frame:nth-child(1) > .step-index",9738,3.662],["gearwin/",390,"glass","#vivetool > .feature-visual > .workflow-strip > div:nth-child(1) > span",16520,4.377],["gearwin/",390,"glass","#vivetool > .feature-visual > .workflow-strip > div:nth-child(2) > span",16520,4.377]];
const contrastKey=r=>JSON.stringify([r.route,r.width,r.theme,r.selector]);
const contrastExpected=new Map(CONTRAST_BASELINE.map(([route,width,theme,selector,y,ratio])=>[contrastKey({route,width,theme,selector}),{y,ratio}]));
const median=a=>[...a].sort((a,b)=>a-b)[1];
function evaluate({manifest,source,integrity,axe,offline,lighthouse,raw,stepOutcome,contrastScreen,contrastRegression,keyboard}){
 const failures=[],measurements=[];const need=(ok,msg)=>{if(!ok)failures.push(msg)};
 need(!!source&&manifest?.source_commit===source,'Package source commit does not match workflow SHA');
 need(manifest?.features===109&&manifest?.products===10&&Array.isArray(manifest?.files)&&manifest.files.length>0,'Package scope or manifest invalid');
 need(integrity===true,'Packaged files do not match SHA-256 manifest');
 need(stepOutcome==='success','Lighthouse execution missing or unsuccessful');
 const seen=new Set();let incomplete=0;
 need(Array.isArray(axe)&&axe.length===EXPECTED_AXE.size,'Expected all 48 axe cases');
 for(const a of Array.isArray(axe)?axe:[]){
  const key=[a.route,a.width,a.theme].join('|');
  need(EXPECTED_AXE.has(key)&&!seen.has(key),'Unexpected or duplicate axe case: '+key);seen.add(key);
  need(Array.isArray(a.violations)&&a.violations.length===0,'Axe findings or missing results: '+key);
  need(Array.isArray(a.incomplete),'Missing manual-review findings: '+key);
  incomplete+=Array.isArray(a.incomplete)?a.incomplete.length:0;
 }
 need(seen.size===EXPECTED_AXE.size,'Incomplete axe case matrix');
 need(offline?.origin_stopped===true&&offline?.feature_records===109&&['initial_opt_in','cache_only_manual','offline_product_fallback','non_document_routes_not_substituted','unregister_and_clear'].every(k=>offline[k]==='pass'),'Offline runtime acceptance incomplete');
 const keyboardKeys=new Set(['390|en-US','390|el-GR','1440|en-US','1440|el-GR']);
 const observedKeyboard=new Set();
 need(Array.isArray(keyboard)&&keyboard.length===4,'Missing keyboard evidence');
 for(const k of Array.isArray(keyboard)?keyboard:[]){
  const key=k.width+'|'+k.locale;
  need(keyboardKeys.has(key)&&!observedKeyboard.has(key)&&k.forced_colors===true&&['skip_link','navigation','search_focus','explorer_reset','lab_keyboard'].every(x=>k[x]==='pass'),'Invalid keyboard evidence: '+key);
  observedKeyboard.add(key);
 }
 const observedContrast=new Set();
 let screened=0,below=0;
 need(contrastScreen?.status==='screening-only'&&Array.isArray(contrastScreen.cases)&&contrastScreen.cases.length===48,'Missing rendered contrast matrix');
 for(const row of contrastScreen?.cases||[]){
  const key=[row.route,row.width,row.theme].join('|');
  need(EXPECTED_AXE.has(key)&&!observedContrast.has(key)&&row.status==='sampled','Missing/duplicate/failed contrast case: '+key);observedContrast.add(key);
  const items=Array.isArray(row.measurements)?row.measurements:[];
  need(Array.isArray(row.measurements)&&row.sampled_selectors===items.length,'Contrast sample count mismatch: '+key);
  for(const item of items){
   const valid=typeof item.selector==='string'&&Number.isFinite(item.min_ratio)&&item.min_ratio>=1&&item.min_ratio<=21&&[3,4.5].includes(item.expected)&&typeof item.below_screening_threshold==='boolean';
   need(valid,'Invalid contrast ratio: '+key);
   if(item.below_screening_threshold||item.min_ratio<item.expected)below++;
  }
  need(row.below_threshold_samples===items.filter(x=>x.below_screening_threshold).length,'Contrast case summary mismatch: '+key);
  screened+=items.length;
 }
 need(observedContrast.size===48&&screened>0&&contrastScreen?.sampled_selectors===screened&&contrastScreen?.diagnostic_errors===0&&contrastScreen?.below_threshold_samples===below&&below===0,'Rendered contrast screening is incomplete or has low samples');
 const observedRegression=new Set();
 let regressionPassed=0;
 need(contrastRegression?.status==='screening-only'&&Array.isArray(contrastRegression.records)&&contrastRegression.records.length===18,'Missing exact contrast regression evidence');
 for(const row of contrastRegression?.records||[]){
  const key=contrastKey(row),expected=contrastExpected.get(key),m=row.measurement;
  const valid=expected&&!observedRegression.has(key)&&row.baseline_ratio===expected.ratio&&row.baseline_scroll_y===expected.y&&row.status==='at-or-above-threshold'&&m?.selector===row.selector&&m.expected===4.5&&m.below_screening_threshold===false&&Number.isFinite(m.min_ratio)&&m.min_ratio>=4.5&&m.min_ratio<=21;
  need(valid,'Missing/low/mismatched historical contrast: '+key);
  observedRegression.add(key);if(valid)regressionPassed++;
 }
 need(regressionPassed===18&&contrastRegression?.expected===18&&contrastRegression?.reported===18&&contrastRegression?.measured===18&&contrastRegression?.at_or_above_threshold===18&&contrastRegression?.below_threshold===0&&contrastRegression?.unmeasured===0,'Historical contrast regression incomplete');
 need(Array.isArray(lighthouse)&&lighthouse.length===CASES.length,'Expected four Lighthouse summaries');
 for(const [page,mode] of CASES){
  const entries=(Array.isArray(lighthouse)?lighthouse:[]).filter(r=>r.page===page&&r.mode===mode),tag=page+'/'+mode;
  need(entries.length===1,'Missing or duplicate Lighthouse summary: '+tag);
  const rec=entries[0],runs=rec?.runs;
  if(!Array.isArray(runs)||runs.length!==3){need(false,'Expected three raw runs: '+tag);continue}
  const values=[];let valid=true;
  for(let i=1;i<=3;i++){
   const name='lighthouse-'+page+'-'+mode+'-'+i+'.json';
   const matches=runs.filter(r=>r.attempt===i&&r.report===name),run=matches[0],actual=raw?.[name];
   if(matches.length!==1||!actual||actual.runtimeError||!CATEGORIES.every(k=>Number.isFinite(actual.categories?.[k]?.score)&&actual.categories[k].score>=0&&actual.categories[k].score<=1&&run.scores?.[k]===Math.round(actual.categories[k].score*100))){need(false,'Invalid or mismatched raw report: '+name);valid=false;continue}
   values.push(run.scores);
  }
  if(!valid)continue;
  const medians=Object.fromEntries(CATEGORIES.map(k=>[k,median(values.map(v=>v[k]))]));
  need(CATEGORIES.every(k=>rec.scores?.[k]===medians[k]),'Reported medians differ from raw runs: '+tag);
  need(medians.performance>=95,'Performance median below 95: '+tag);
  measurements.push({page,mode,medians,performance_runs:values.map(v=>v.performance)});
 }
 return {schema:1,source_commit:source||null,publication_ready:failures.length===0,failures,axe_cases:seen.size,axe_incomplete_rule_records:incomplete,lighthouse:measurements,keyboard_cases:observedKeyboard.size,contrast_screened:screened,contrast_below_threshold:below,contrast_regression_passed:regressionPassed,limitations:['Local lab measurements only','Contrast screening covers sampled text only; manual WCAG and physical devices not certified','Provider authorization and live deployment are separate','Native installers and R7 approval not covered']};
}
function selftest(){
 function fixture(){
  const raw={},lighthouse=CASES.map(([page,mode])=>{
   const runs=[1,2,3].map(attempt=>{const report='lighthouse-'+page+'-'+mode+'-'+attempt+'.json',scores={performance:98,accessibility:100,'best-practices':100,seo:100};raw[report]={categories:Object.fromEntries(CATEGORIES.map(k=>[k,{score:scores[k]/100}]))};return {attempt,report,scores}});
   return {page,mode,runs,scores:{...runs[0].scores}};
  });
  const keyboard=['390|en-US','390|el-GR','1440|en-US','1440|el-GR'].map(k=>{const [w,locale]=k.split('|');return {width:+w,locale,forced_colors:true,skip_link:'pass',navigation:'pass',search_focus:'pass',explorer_reset:'pass',lab_keyboard:'pass'}});
  const contrastScreen={status:'screening-only',diagnostic_errors:0,sampled_selectors:48,below_threshold_samples:0,cases:[...EXPECTED_AXE].map(k=>{const [route,width,theme]=k.split('|');return {route,width:+width,theme,status:'sampled',sampled_selectors:1,below_threshold_samples:0,measurements:[{selector:'h1',min_ratio:7,expected:4.5,below_screening_threshold:false}]}})};
  const contrastRegression={status:'screening-only',expected:18,reported:18,measured:18,at_or_above_threshold:18,below_threshold:0,unmeasured:0,records:CONTRAST_BASELINE.map(([route,width,theme,selector,y,ratio])=>({route,width,theme,selector,baseline_ratio:ratio,baseline_scroll_y:y,status:'at-or-above-threshold',measurement:{selector,expected:4.5,min_ratio:6,below_screening_threshold:false}}))};
  return {keyboard,contrastScreen,contrastRegression,source:'fixture',manifest:{source_commit:'fixture',features:109,products:10,files:[{}]},integrity:true,stepOutcome:'success',axe:[...EXPECTED_AXE].map(k=>{const [route,width,theme]=k.split('|');return {route,width:+width,theme,violations:[],incomplete:[]}}),offline:{origin_stopped:true,feature_records:109,initial_opt_in:'pass',cache_only_manual:'pass',offline_product_fallback:'pass',non_document_routes_not_substituted:'pass',unregister_and_clear:'pass'},lighthouse,raw};
 }
 const tests=[
  ['valid evidence',()=>{},true],
  ['missing keyboard',f=>delete f.keyboard,false],
  ['keyboard focus failure',f=>f.keyboard[0].search_focus='fail',false],
  ['duplicate keyboard',f=>f.keyboard[1]=f.keyboard[0],false],
  ['missing contrast',f=>delete f.contrastScreen,false],
  ['duplicate contrast case',f=>f.contrastScreen.cases[1]=f.contrastScreen.cases[0],false],
  ['contrast diagnostic failure',f=>f.contrastScreen.cases[0].status='diagnostic-error',false],
  ['new low contrast',f=>{f.contrastScreen.cases[0].measurements[0].min_ratio=4.2;f.contrastScreen.cases[0].measurements[0].below_screening_threshold=true;f.contrastScreen.cases[0].below_threshold_samples=1;f.contrastScreen.below_threshold_samples=1},false],
  ['missing exact sample',f=>f.contrastRegression.records.pop(),false],
  ['duplicate exact sample',f=>f.contrastRegression.records[1]=f.contrastRegression.records[0],false],
  ['unmeasured exact sample',f=>{f.contrastRegression.records[0].measurement=null;f.contrastRegression.records[0].status='unmeasured'},false],
  ['lower exact ratio',f=>f.contrastRegression.records[0].measurement.min_ratio=4.4,false],
  ['wrong historical ratio',f=>f.contrastRegression.records[0].baseline_ratio=0,false],
  ['wrong commit',f=>f.source='other',false],
  ['bad integrity',f=>f.integrity=false,false],
  ['missing axe case',f=>f.axe.pop(),false],
  ['duplicate axe case',f=>f.axe[1]=f.axe[0],false],
  ['axe violation',f=>f.axe[0].violations=[{}],false],
  ['missing manual review record',f=>delete f.axe[0].incomplete,false],
  ['offline not proven',f=>f.offline.origin_stopped=false,false],
  ['Lighthouse failed',f=>f.stepOutcome='failure',false],
  ['missing summary',f=>f.lighthouse.pop(),false],
  ['missing raw report',f=>delete f.raw[f.lighthouse[0].runs[0].report],false],
  ['fabricated median',f=>f.lighthouse[0].scores.performance=100,false],
  ['mismatched raw score',f=>f.raw[f.lighthouse[0].runs[0].report].categories.performance.score=.99,false],
  ['below target median',f=>{for(const r of f.lighthouse[0].runs){r.scores.performance=94;f.raw[r.report].categories.performance.score=.94}f.lighthouse[0].scores.performance=94},false],
  ['manual findings retained, not automatic violations',f=>f.axe[0].incomplete=[{}],true]
 ];
 for(const [name,mutate,expected] of tests){const f=fixture();mutate(f);if(evaluate(f).publication_ready!==expected)throw Error('FAIL '+name)}
 return tests.length;
}

if(typeof module!=='undefined')module.exports={evaluate,selftest};
if(typeof require!=='undefined'&&require.main===module){
 const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
 if(process.argv.includes('--self-test')){console.log('PASS:',selftest(),'publication gate tests');process.exit(0)}
 const root=path.resolve(process.argv[2]||'/tmp/gs-public'),out=path.resolve(process.argv[3]||'/tmp/gs-website-previews');
 const read=p=>{try{return JSON.parse(fs.readFileSync(p,'utf8'))}catch{return null}};
 const manifest=read(path.join(root,'site-manifest.json'));
 let integrity=false;
 try{
  const expected=new Set(['site-manifest.json']);
  for(const item of manifest.files){
   if(typeof item.path!=='string'||item.path.includes('\\')||path.isAbsolute(item.path)||item.path.split('/').some(x=>!x||x==='.'||x==='..')||expected.has(item.path))throw Error('unsafe or duplicate path');
   const p=path.join(root,item.path),stat=fs.lstatSync(p);if(!stat.isFile()||stat.isSymbolicLink()||!fs.realpathSync(p).startsWith(fs.realpathSync(root)+path.sep))throw Error('unsafe file');
   const data=fs.readFileSync(p);if(data.length!==item.bytes||crypto.createHash('sha256').update(data).digest('hex')!==item.sha256)throw Error('digest mismatch');
   expected.add(item.path);
  }
  const actual=new Set();
  function walk(dir){for(const e of fs.readdirSync(dir,{withFileTypes:true})){const p=path.join(dir,e.name);if(e.isDirectory())walk(p);else if(e.isFile())actual.add(path.relative(root,p).split(path.sep).join('/'));else throw Error('unexpected entry')}}
  walk(root);integrity=actual.size===expected.size&&[...actual].every(p=>expected.has(p));
 }catch(e){console.error('Integrity:',e.message)}
 const raw={};for(const [page,mode] of CASES)for(let i=1;i<=3;i++){const name='lighthouse-'+page+'-'+mode+'-'+i+'.json';raw[name]=read(path.join(out,name))}
 const result=evaluate({manifest,source:process.env.GITHUB_SHA,integrity,stepOutcome:process.env.GS_LIGHTHOUSE_OUTCOME,axe:read(path.join(out,'accessibility-performance-baseline.json')),offline:read(path.join(out,'offline-runtime-report.json')),lighthouse:read(path.join(out,'lighthouse-summary.json')),keyboard:read(path.join(out,'keyboard-accessibility-report.json')),contrastScreen:read(path.join(out,'rendered-contrast-screening.json')),contrastRegression:read(path.join(out,'contrast-pass23-regression.json')),raw});
 fs.mkdirSync(out,{recursive:true});fs.writeFileSync(path.join(out,'publication-readiness.json'),JSON.stringify(result,null,2)+'\n');
 if(process.env.GITHUB_OUTPUT)fs.appendFileSync(process.env.GITHUB_OUTPUT,'ready='+result.publication_ready+'\n');
 if(process.env.GITHUB_STEP_SUMMARY)fs.appendFileSync(process.env.GITHUB_STEP_SUMMARY,'## Website publication readiness\n\n'+(result.publication_ready?'PASS — lab quality gate met.':'BLOCKED — preview artifact remains available.')+'\n\n'+result.failures.map(x=>'- '+x).join('\n')+'\n\nManual accessibility, physical devices, provider setup and live publication remain separate.\n');
 console.log('PUBLICATION_READINESS',JSON.stringify(result));
}

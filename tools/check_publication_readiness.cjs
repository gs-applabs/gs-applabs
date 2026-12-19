/* Publication readiness: verified artifact remains downloadable even if a quality gate fails.
 * All measurements are local lab results, not full WCAG or field certification. */
'use strict';
const CASES=[['home','mobile'],['home','desktop'],['features','mobile'],['features','desktop']];
const CATEGORIES=['performance','accessibility','best-practices','seo'];
const ROUTES=['/','features/','support.html','showcase.html','opsis/','gearwin/','media/','crawler/','kombos/','chronikologio/','hellenika/','world-literature/','enfia/','opsis-ui/'];
const EXPECTED_AXE=new Set([...ROUTES.map(r=>[r,1440]),['/',390],['gearwin/',390]].flatMap(([r,w])=>['dark','light','glass'].map(t=>[r,w,t].join('|'))));
const median=a=>[...a].sort((a,b)=>a-b)[1];
function evaluate({manifest,source,integrity,axe,offline,lighthouse,raw,stepOutcome}){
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
 return {schema:1,source_commit:source||null,publication_ready:failures.length===0,failures,axe_cases:seen.size,axe_incomplete_rule_records:incomplete,lighthouse:measurements,limitations:['Local lab measurements only','Manual WCAG and physical devices not certified','Provider authorization and live deployment are separate','Native installers and R7 approval not covered']};
}
function selftest(){
 function fixture(){
  const raw={},lighthouse=CASES.map(([page,mode])=>{
   const runs=[1,2,3].map(attempt=>{const report='lighthouse-'+page+'-'+mode+'-'+attempt+'.json',scores={performance:98,accessibility:100,'best-practices':100,seo:100};raw[report]={categories:Object.fromEntries(CATEGORIES.map(k=>[k,{score:scores[k]/100}]))};return {attempt,report,scores}});
   return {page,mode,runs,scores:{...runs[0].scores}};
  });
  return {source:'fixture',manifest:{source_commit:'fixture',features:109,products:10,files:[{}]},integrity:true,stepOutcome:'success',axe:[...EXPECTED_AXE].map(k=>{const [route,width,theme]=k.split('|');return {route,width:+width,theme,violations:[],incomplete:[]}}),offline:{origin_stopped:true,feature_records:109,initial_opt_in:'pass',cache_only_manual:'pass',offline_product_fallback:'pass',non_document_routes_not_substituted:'pass',unregister_and_clear:'pass'},lighthouse,raw};
 }
 const tests=[
  ['valid evidence',()=>{},true],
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
 const result=evaluate({manifest,source:process.env.GITHUB_SHA,integrity,stepOutcome:process.env.GS_LIGHTHOUSE_OUTCOME,axe:read(path.join(out,'accessibility-performance-baseline.json')),offline:read(path.join(out,'offline-runtime-report.json')),lighthouse:read(path.join(out,'lighthouse-summary.json')),raw});
 fs.mkdirSync(out,{recursive:true});fs.writeFileSync(path.join(out,'publication-readiness.json'),JSON.stringify(result,null,2)+'\n');
 if(process.env.GITHUB_OUTPUT)fs.appendFileSync(process.env.GITHUB_OUTPUT,'ready='+result.publication_ready+'\n');
 if(process.env.GITHUB_STEP_SUMMARY)fs.appendFileSync(process.env.GITHUB_STEP_SUMMARY,'## Website publication readiness\n\n'+(result.publication_ready?'PASS — lab quality gate met.':'BLOCKED — preview artifact remains available.')+'\n\n'+result.failures.map(x=>'- '+x).join('\n')+'\n\nManual accessibility, physical devices, provider setup and live publication remain separate.\n');
 console.log('PUBLICATION_READINESS',JSON.stringify(result));
}

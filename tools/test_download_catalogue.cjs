/* Offline regression checks using the committed published-release snapshot.
   Mutations are synthetic negative cases, not new release approvals. */
function run(site, catalogueText) {
  const snapshot=JSON.parse(catalogueText.split('=').slice(1).join('=').trim().replace(/;$/,''));
  const start=site.indexOf('const releaseRepos='), end=site.indexOf('function bind(',start);
  if(start<0||end<0)throw Error('Release validation block missing');
  const factory=new Function('data',site.slice(start,end)+'\nreturn releaseRecord;');
  const names=Object.keys(snapshot.releases);
  let passed=0;
  function check(name,condition){if(!condition)throw Error('FAIL '+name);passed++;console.log('PASS '+name)}
  const baseline=factory(snapshot);
  for(const name of names)check(name+' current catalogue record',!!baseline(name));
  check('unlisted product rejected',!baseline('HELLENIKA'));
  const changes=[
    ['cross-product installer URL',r=>r.installer.url=r.installer.url.replace('/GearWin/','/Opsis/')],
    ['generic latest URL',r=>r.installer.url='https://github.com/gs-applabs/GearWin/releases/latest'],
    ['checksum mismatch',r=>r.checksum=r.checksum.replace('.sha256','.txt')],
    ['release tag mismatch',r=>r.release=r.release.replace(r.tag,'v0.0.0')],
    ['prerelease tag',r=>r.tag='v99.0.0-beta'],
    ['negative size',r=>r.installer.size=-1],
    ['negative download count',r=>r.installer.downloads=-1],
    ['unsafe filename',r=>r.installer.name='../Setup.exe'],
    ['invalid SHA-256',r=>r.installer.sha256='bad'],
    ['external portable URL',r=>r.portable='https://example.com/a-portable.zip'],
    ['wrong asset type',r=>r.installer.name='Setup.zip']
  ];
  for(const [name,mutate] of changes){const copy=JSON.parse(JSON.stringify(snapshot));mutate(copy.releases.GearWin);check(name,!factory(copy)('GearWin'))}
  check('missing record rejected',!factory({releases:{}})('GearWin'));
  const before=JSON.stringify(snapshot);
  const copy=JSON.parse(before),g=copy.releases.GearWin;
  const oldTag=g.tag;g.tag='v99.0.0';g.installer.name='GearWin-Setup-99.0.0.exe';g.installer.url='https://github.com/gs-applabs/GearWin/releases/download/'+g.tag+'/'+g.installer.name;g.checksum=g.installer.url+'.sha256';g.release='https://github.com/gs-applabs/GearWin/releases/tag/'+g.tag;g.portable=null;
  check('synthetic coherent metadata updates exact link',factory(copy)('GearWin').installer.url===g.installer.url);
  check('synthetic update does not mutate original snapshot',JSON.stringify(snapshot)===before&&baseline('GearWin').tag===oldTag);
  check('OS-specific labels require matching tag',site.includes('rule?.tag===record.tag?record:null'));
  check('Linux remains disabled pending verified package',site.includes('Roadmap · no verified installer')&&site.includes("status.disabled=true"));
  check('SourceForge remains disabled pending configuration',site.includes('mirror.disabled=true'));
  const mirrorFactory=new Function('data',site.slice(start,end)+'\nreturn mirrorRecord;');
  const mirrorCopy=JSON.parse(JSON.stringify(snapshot)),entry=mirrorCopy.releases.GearWin;
  entry.installer.sha256='a'.repeat(64);
  const path=entry.tag+'/'+entry.installer.name;
  entry.mirror={project:'fixture-only',path,tag:entry.tag,sha256:entry.installer.sha256,bytes:entry.installer.size,url:'https://sourceforge.net/projects/fixture-only/files/'+path+'/download'};
  check('exact mirror identity accepted in synthetic fixture',!!mirrorFactory(mirrorCopy)('GearWin'));
  entry.mirror.sha256='b'.repeat(64);
  check('wrong mirror digest rejected',!mirrorFactory(mirrorCopy)('GearWin'));
  entry.mirror.sha256=entry.installer.sha256;entry.mirror.url='https://example.com/setup.exe';
  check('wrong mirror origin rejected',!mirrorFactory(mirrorCopy)('GearWin'));
  const unconfigured=JSON.parse(JSON.stringify(snapshot));for(const r of Object.values(unconfigured.releases))delete r.mirror;
  check('unconfigured catalogue has no active mirror',!mirrorFactory(unconfigured)('GearWin'));
  return passed;
}
if(typeof module!=='undefined')module.exports=run;
if(typeof require!=='undefined'&&typeof module!=='undefined'&&require.main===module){
  const fs=require('node:fs'),path=require('node:path');
  const root=path.resolve(__dirname,'..');
  console.log(run(fs.readFileSync(path.join(root,'site.js'),'utf8'),fs.readFileSync(path.join(root,'release-data.js'),'utf8'))+' checks passed');
}

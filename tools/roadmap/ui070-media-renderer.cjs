'use strict';
// Reuse the production application's real BrowserWindow. No fake DOM, no new renderer.
const {app, BrowserWindow} = require('electron');
const fs = require('node:fs');
const path = require('node:path');
const delay = ms => new Promise(resolve => setTimeout(resolve, ms));
const out = process.env.UI070_MEDIA_EVIDENCE;
const captures = [];
const checks = [];
const requireCondition = (ok, message) => { if (!ok) throw new Error(message); };

(async () => {
  requireCondition(out, 'Evidence directory required');
  fs.mkdirSync(out, {recursive:true});
  const runtime = {expected:process.env.UI070_ELECTRON_EXPECTED,actual:process.versions.electron||null,
    chromium:process.versions.chrome||null,executable:process.execPath};
  fs.writeFileSync(path.join(out,'electron-runtime-actual.json'),JSON.stringify(runtime,null,2));
  requireCondition(runtime.expected && runtime.actual===runtime.expected,
    'Electron runtime differs from lock: expected '+runtime.expected+', actual '+runtime.actual);
  requireCondition(runtime.chromium && path.resolve(runtime.executable).toLowerCase()===path.resolve(process.env.UI070_ELECTRON_PATH).toLowerCase(),
    'Unexpected Electron process executable or Chromium missing');
  await app.whenReady();
  let win;
  const deadline = Date.now() + 60000;
  while (Date.now() < deadline) {
    win = BrowserWindow.getAllWindows().find(w => w.webContents.getURL().endsWith('/renderer/index.html') && !w.webContents.isLoading());
    if (win) break;
    await delay(250);
  }
  requireCondition(win, 'Real Media Suite renderer missing');
  win.setSize(1440,900);
  await delay(1000);
  const exec = js => win.webContents.executeJavaScript(js, true);
  requireCondition(await exec(`(() => {
    const tab = document.querySelector('.tab-btn[data-tab="settings"]');
    if (!tab) return false;
    tab.click();
    return !!document.getElementById('visualTreatmentSeg') &&
      !!document.querySelector('#tab-settings.active');
  })()`), 'Settings not activated');
  const state = () => exec(`(() => {
    const root = document.documentElement;
    const style = getComputedStyle(root);
    return {theme:root.dataset.theme || '',layout:root.dataset.layout || '',
      treatment:root.dataset.visualTreatment || '',
      effective:root.dataset.visualTreatmentEffective || '',
      radius:style.getPropertyValue('--opsis-radius').trim(),
      focus:style.getPropertyValue('--opsis-focus').trim(),
      selected:Array.from(document.querySelectorAll('#visualTreatmentSeg [aria-pressed="true"]')).map(b=>b.dataset.treatment)};
  })()`);
  async function capture(name) {
    await delay(500);
    const image = await win.webContents.capturePage();
    requireCondition(!image.isEmpty() && image.getSize().width >= 400 && image.getSize().height >= 300, 'Empty renderer capture: '+name);
    const file = name+'.png';
    fs.writeFileSync(path.join(out,file),image.toPNG());
    captures.push(file);
  }
  const themes = [];
  for (let i=0;i<2;i++) {
    if (i) {
      requireCondition(await exec(`(() => {const button=document.getElementById('btnThemeToggle'); if(!button)return false;button.click();return true;})()`),'Theme toggle missing');
      await delay(500);
    }
    const before = await state();
    themes.push(before.theme);
    requireCondition(before.radius && before.focus, 'Producer CSS tokens not loaded');
    for (const treatment of ['standard','signatureglass']) {
      requireCondition(await exec(`(() => {const button=document.querySelector('#visualTreatmentSeg [data-treatment="${treatment}"]'); if(!button)return false; button.click(); return true;})()`), 'Treatment control missing');
      await delay(300);
      const after = await state();
      requireCondition(after.treatment===treatment && after.selected.length===1 && after.selected[0]===treatment,'Treatment state/ARIA mismatch');
      requireCondition(after.theme===before.theme && after.layout===before.layout,'Treatment changed host palette or layout');
      if(treatment==='signatureglass')requireCondition(['glass','solid'].includes(after.effective),'Missing effective material state');
      checks.push(after);
      await capture('theme-'+i+'-'+treatment);
    }
  }
  requireCondition(themes[0]!==themes[1],'Real theme switch did not change palette');
  fs.writeFileSync(path.join(out,'renderer.json'),JSON.stringify({source:process.env.MEDIA_REF,status:'PASS',checks,captures,scope:'actual Electron renderer, CSS tokens, treatment controls and screenshots; not human physical review'},null,2));
  app.exit(0);
})().catch(err=>{console.error(err); if(out)fs.writeFileSync(path.join(out,'renderer-error.txt'),String(err.stack||err));app.exit(1);});
setTimeout(()=>app.exit(2),135000).unref();

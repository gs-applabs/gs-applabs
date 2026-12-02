"""Check the real public GitHub profile in Chromium, not an imitation."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import json,re
import xml.etree.ElementTree as ET
out=Path('/tmp/gs-profile-check');out.mkdir(exist_ok=True)
root=Path.cwd()
s=(root/'README.md').read_text(encoding='utf-8')
assert s.count('<picture>')==s.count('</picture>')
for path in re.findall(r'(?:src|srcset)="(assets/[^"]+)"',s):
    assert (root/path).is_file(),path
for p in (root/'assets').rglob('*.svg'):
    ET.parse(p)
assert not re.search(r'gs-applabs/(?:Opsis\\.UI|EnfiaPro|Pagkosmia-Logotechnia)(?:["/]|$)',s)
report=[]
with sync_playwright() as p:
    browser=p.chromium.launch(headless=True)
    for mode in ('light','dark'):
        for device,width,height in [('desktop',1440,1000),('mobile',390,844)]:
            page=browser.new_page(viewport={'width':width,'height':height},color_scheme=mode,locale='en-US',is_mobile=device=='mobile',has_touch=device=='mobile')
            response=page.goto('https://github.com/gs-applabs',wait_until='domcontentloaded',timeout=90000)
            assert response and response.ok,f'GitHub status {response.status if response else None}'
            hero=page.locator('img[alt="GS App Labs — Independent Software Studio"]').first
            hero.wait_for(state='visible',timeout=45000)
            hero.scroll_into_view_if_needed()
            page.wait_for_function("(el)=>el.complete && el.naturalWidth>0",arg=hero.element_handle(),timeout=45000)
            actual=hero.evaluate('(img)=>img.currentSrc')
            assert f'-{mode}.svg' in actual,actual
            article=hero.locator('xpath=ancestor::article[1]')
            if article.count()==0:article=hero.locator('xpath=ancestor::div[contains(@class,"markdown-body")][1]')
            assert article.count()>0,'Profile README not located'
            images=article.locator('img')
            broken=[]
            for img in images.all():
                if not img.is_visible():continue
                try:
                    img.scroll_into_view_if_needed(timeout=10000)
                    page.wait_for_function('(img)=>img.complete && img.naturalWidth>0',arg=img.element_handle(),timeout=15000)
                except Exception:
                    broken.append(img.get_attribute('alt') or img.get_attribute('src'))
            page.evaluate('window.scrollTo(0,0)')
            page.screenshot(path=str(out/f'{mode}-{device}.png'),full_page=True)
            report.append({'theme':mode,'device':device,'banner':actual,'broken_images':broken,'viewport':width,'document_width':page.evaluate('document.documentElement.scrollWidth')})
            page.close()
    browser.close()
(out/'report.json').write_text(json.dumps(report,indent=2))
assert all(not x['broken_images'] for x in report),report
print('PASS: actual public GitHub profile in four theme/viewport combinations')

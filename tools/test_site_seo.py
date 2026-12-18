"""Offline SEO metadata checks against a temporary miniature website."""
import json,tempfile,unittest
from pathlib import Path
from build_site_seo import build,canonical_base
class SeoTests(unittest.TestCase):
    def fixture(self,root):
        (root/'product-features.js').write_text('window.GS_PRODUCT_FEATURES = '+json.dumps({'gearwin':{}})+';')
        for page in ['index.html','support.html','showcase.html','features/index.html','features.html','gearwin/index.html','gearwin.html']:
            p=root/page;p.parent.mkdir(parents=True,exist_ok=True);p.write_text('<html><head><title>Test</title></head><body></body></html>')
    def test_unknown_host(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);self.fixture(root)
            self.assertEqual(build(root),{'robots.txt'})
            self.assertNotIn('rel="canonical"',(root/'index.html').read_text())
            self.assertIn('Content-Security-Policy',(root/'index.html').read_text())
            self.assertIn('noindex,follow',(root/'gearwin.html').read_text())
    def test_project_site(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);self.fixture(root);base='https://example.test/portal/'
            self.assertEqual(build(root,base),{'robots.txt','sitemap.xml'})
            self.assertIn(base+'gearwin/',(root/'gearwin.html').read_text())
            self.assertNotIn(base+'gearwin.html',(root/'sitemap.xml').read_text())
            self.assertIn('Sitemap: '+base+'sitemap.xml',(root/'robots.txt').read_text())
    def test_invalid_base(self):
        for v in ['http://example.test','https://user@example.test','https://example.test/?x=1','https://example.test/../','https://example.test/#x']:
            with self.assertRaises(ValueError):canonical_base(v)
if __name__=='__main__':unittest.main()

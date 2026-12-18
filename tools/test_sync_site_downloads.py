"""Synthetic regression fixtures; do not authorize releases."""
import unittest
from sync_site_downloads import sync_html,validate
class FallbackTests(unittest.TestCase):
    def setUp(self):
        tag="v99.0.0";u="https://github.com/gs-applabs/GearWin/releases/download/"+tag+"/Setup.exe"
        self.r={"tag":tag,"installer":{"name":"Setup.exe","url":u,"size":1500000,"downloads":3},"checksum":u+".sha256","release":"https://github.com/gs-applabs/GearWin/releases/tag/"+tag,"portable":None}
    def test_exact_fallback(self):
        old='<span data-version="GearWin"></span><td data-size="GearWin">old</td><a data-download="GearWin" href="old">Download</a><a data-checksum="GearWin" href="old">SHA</a>'
        validate("GearWin",self.r)
        new=sync_html(old,{"GearWin":self.r})
        self.assertIn(">v99.0.0</span>",new);self.assertIn(">1.5 MB</td>",new)
        self.assertIn(self.r["installer"]["url"],new);self.assertIn(self.r["checksum"],new)
    def test_wrong_repo(self):
        with self.assertRaises(AssertionError):validate("Opsis",self.r)
    def test_missing_portable(self):
        new=sync_html('<a data-portable="GearWin" href="old">ZIP</a>',{"GearWin":self.r})
        self.assertNotIn('href=',new);self.assertIn('hidden',new)
    def test_unlisted(self):
        with self.assertRaises(KeyError):sync_html('<a data-download="HELLENIKA" href="old">Download</a>',{"GearWin":self.r})
if __name__=="__main__":unittest.main()

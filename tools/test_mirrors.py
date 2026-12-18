"""Offline test fixture; no real SourceForge project or release approval."""
import unittest
from verify_mirrors import replica,validate_url
class Mirrors(unittest.TestCase):
    def setUp(self):
        self.hash="a"*64;self.repo="GearWin";self.tag="v99.0.0";self.name="Setup-test.exe"
        self.r={"tag":self.tag,"installer":{"name":self.name,"size":4,"sha256":self.hash,"url":"https://github.com/gs-applabs/GearWin/releases/download/"+self.tag+"/"+self.name}}
        self.approved={"tag":self.tag,"installer":{"name":self.name,"bytes":4,"sha256":self.hash}}
        self.config={"project":"fixture-only","prefix":[]}
    def test_exact_identity(self):
        m=replica(self.repo,self.r,self.approved,self.config,lambda u,n:self.hash)
        self.assertEqual(m["sha256"],self.hash)
        self.assertEqual(m["path"],self.tag+"/"+self.name)
    def test_no_approval(self):
        self.assertIsNone(replica(self.repo,self.r,None,self.config,lambda *_:self.fail("network")))
    def test_mismatch(self):
        with self.assertRaises(ValueError):replica(self.repo,self.r,self.approved,self.config,lambda *_:"b"*64)
    def test_wrong_version(self):
        self.approved["tag"]="v98.0.0"
        with self.assertRaises(ValueError):replica(self.repo,self.r,self.approved,self.config,lambda *_:self.fail("network"))
    def test_redirect(self):
        for url in ["http://downloads.sourceforge.net/file","https://example.com/file","https://evil.dl.sourceforge.net.example.com/file","https://user@downloads.sourceforge.net/file"]:
            with self.assertRaises(ValueError):validate_url(url)
        self.assertEqual(validate_url("https://downloads.sourceforge.net/file"),"https://downloads.sourceforge.net/file")
if __name__=="__main__":unittest.main()

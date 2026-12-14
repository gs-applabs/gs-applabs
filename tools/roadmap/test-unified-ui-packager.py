"""Independent synthetic acceptance of the canonical packer, never a release gate substitute.
Usage: python test-unified-ui-packager.py /path/to/opsis-ui/tools/package-unified-ui.py
"""
import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import unittest
import zipfile

PACKER = Path(sys.argv.pop(1)).resolve()
SPEC = importlib.util.spec_from_file_location('canonical_packer', PACKER)
MOD = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MOD)
SOURCE = '86e34e326175d818b8e9de756c2bc2a84fe741b6'
RUNS = ('49213215998', '49213215909', '49213215915')
COMPOSITION = 'Opsis.UI-0.7.0-composition-candidate.zip'
WPF = 'Opsis.UI.Wpf-0.6.1-net11-reproducible.zip'
OUTPUT = 'Opsis.UI-unified-0.7.0-development.zip'


def encoded(data):
    return json.dumps(data).encode('utf-8')


def write_zip(directory, name, entries):
    path = directory / name
    with zipfile.ZipFile(path, 'w') as archive:
        for key, value in entries.items():
            archive.writestr(key, value)
    (directory / (name + '.sha256')).write_text(f'{MOD.sha(path.read_bytes())}  {name}\n', encoding='ascii')


class Packaging(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.inputs = self.root / 'inputs'
        self.dest = self.root / 'dist'
        for name in ('winforms', 'composition', 'host', 'wpf'):
            (self.inputs / name).mkdir(parents=True)
        self.license = self.root / 'LICENSE'
        self.license.write_bytes(b'Synthetic license text\n')
        self.dlls = {n: ('synthetic:' + n).encode() for n in ('Opsis.UI.dll', 'Opsis.UI.Composition.dll', 'Opsis.UI.Composition.Native.dll')}
        hashes = {n: MOD.sha(d) for n, d in self.dlls.items()}
        win = self.inputs / 'winforms'
        (win / 'Opsis.UI.dll').write_bytes(self.dlls['Opsis.UI.dll'])
        (win / 'manifest.json').write_bytes(encoded(dict(source=SOURCE, run=RUNS[0], version='0.7.0', assemblyVersion='0.1.0.0', sha256=hashes['Opsis.UI.dll'])))
        self.comp = dict(self.dlls, LICENSE=self.license.read_bytes(), **{'composition-manifest.json': encoded(dict(source=SOURCE, version='0.7.0', files=hashes))})
        self.host = dict(source=SOURCE, hostVersion='3.6.0.3800', hostSource='a'*40, files=hashes)
        (self.inputs / 'host' / 'provider-identity.json').write_bytes(encoded(self.host))
        wpf = b'synthetic WPF binary; NOT a real DLL'
        digest = MOD.sha(wpf)
        self.wp = {'LICENSE':self.license.read_bytes(), 'Opsis.UI.Wpf.dll':wpf, 'Opsis.UI.Wpf.dll.sha256':f'{digest}  Opsis.UI.Wpf.dll\n'.encode(), 'manifest.json':encoded(dict(source=SOURCE,version='0.6.1',assemblyVersion='0.6.1.0',sha256=digest))}
        self.write_inputs()

    def write_inputs(self):
        write_zip(self.inputs / 'composition', COMPOSITION, self.comp)
        write_zip(self.inputs / 'wpf', WPF, self.wp)

    def package(self, dest=None):
        MOD.package(self.inputs, SOURCE, *RUNS, self.license, dest or self.dest)

    def reject(self, expected):
        with self.assertRaisesRegex(ValueError, expected):
            self.package()
        self.assertFalse((self.dest / OUTPUT).exists())

    def test_exact_package_and_deterministic_readback(self):
        self.package()
        second = self.root / 'dist2'
        self.package(second)
        data = (self.dest / OUTPUT).read_bytes()
        self.assertEqual(data, (second / OUTPUT).read_bytes())
        self.assertEqual((self.dest / (OUTPUT+'.sha256')).read_text().split(), [MOD.sha(data), OUTPUT])
        with zipfile.ZipFile(self.dest / OUTPUT) as z:
            self.assertEqual(set(z.namelist()), set(self.dlls) | {'Opsis.UI.Wpf.dll','LICENSE','manifest.json'})
            manifest = json.loads(z.read('manifest.json'))
            self.assertEqual(manifest['source'], SOURCE)
            self.assertEqual(manifest['physicalAcceptance'], 'NOT_TESTED')
            for name, digest in manifest['files'].items():
                self.assertEqual(MOD.sha(z.read(name)), digest)

    def test_crlf_license_rejected(self):
        self.wp['LICENSE'] = b'Synthetic license text\r\n'
        self.write_inputs()
        self.reject('License mismatch')

    def test_mixed_source_rejected(self):
        manifest = json.loads(self.wp['manifest.json']); manifest['source'] = 'b'*40
        self.wp['manifest.json'] = encoded(manifest)
        self.write_inputs()
        self.reject('Wrong WPF artifact')

    def test_wrong_wpf_bytes_rejected(self):
        self.wp['Opsis.UI.Wpf.dll'] += b'tampered'
        self.write_inputs()
        self.reject('Wrong WPF artifact')

    def test_wrong_host_hash_rejected(self):
        self.host['files']['Opsis.UI.Composition.Native.dll'] = '0'*64
        (self.inputs / 'host' / 'provider-identity.json').write_bytes(encoded(self.host))
        self.reject('Different tested binary')

    def test_duplicate_core_rejected(self):
        duplicate = self.inputs / 'winforms' / 'duplicate'; duplicate.mkdir()
        (duplicate / 'Opsis.UI.dll').write_bytes(self.dlls['Opsis.UI.dll'])
        self.reject('Expected one Opsis.UI.dll')

    def test_extra_zip_member_rejected(self):
        self.comp['extra.dll'] = b'unexpected'
        self.write_inputs()
        self.reject('Unexpected ZIP contents')

    def test_bad_zip_hash_rejected(self):
        (self.inputs / 'wpf' / (WPF+'.sha256')).write_text('0'*64+'  '+WPF+'\n')
        self.reject('Bad ZIP checksum')

if __name__ == '__main__':
    unittest.main(verbosity=2)

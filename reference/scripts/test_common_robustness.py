import os
import tempfile
import unittest
import zipfile

import common


class Test_camelCase_empty(unittest.TestCase):
    def test_empty_and_punctuation_only(self):
        self.assertEqual(common.camelCase(''), '')
        self.assertEqual(common.camelCase('!!!'), '')


class Test_get_filenames_zip(unittest.TestCase):
    def test_zip_members_listed(self):
        with tempfile.TemporaryDirectory() as d:
            zp = os.path.join(d, 'a.zip')
            with zipfile.ZipFile(zp, 'w') as z:
                z.writestr('x.fits', b'data')
            out = common.get_filenames([d], patterns=[r'.*\.fits$'], zips=True)
            self.assertEqual(out, [os.path.join(zp, 'x.fits')])


if __name__ == '__main__':
    unittest.main()

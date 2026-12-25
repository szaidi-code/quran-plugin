import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import study


class StudyTest(unittest.TestCase):
    def setUp(self):
        self.row = dict(verse_key='2:45', arabic='a', english='Seek help through patience.')

    def test_reference(self):
        with patch.object(study, 'Client') as client, patch.object(study, 'get', return_value=b'{"verse":{"verse_key":"2:45","text_indopak":"b"}}'):
            client.return_value.tool.return_value = {'verses':[self.row]}
            row = study.study('2:45')['results'][0]
            self.assertEqual((row['surah'],row['ayah'],row['arabic']),(2,45,'b'))
            client.return_value.tool.assert_called_once_with('fetch_translation',surah=2,ayah=45,edition='en.yusufali-shakir')

    def test_fallback(self):
        with patch.object(study,'get',side_effect=OSError()):
            self.assertEqual(study.enrich(self.row)['arabic'],'a')

    def test_invalid(self):
        with self.assertRaises(ValueError):
            study.enrich({'verse_key':'2:45/other'})

    def test_summary(self):
        with patch.dict(study.os.environ,{'QURAN_OLLAMA_MODEL':'local'}), patch.object(study.http,'urlopen') as post:
            result=post.return_value.__enter__.return_value
            result.read.return_value=b'{"response":"Answer [2:45]"}'
            rows=[dict(ayah_key='2:45',translation='Sample')]
            self.assertEqual(study.summary('question',rows),'Answer [2:45]')
            result.read.return_value=b'{"response":"Answer [3:7]"}'
            self.assertEqual(study.summary('question',rows),'')


if __name__=='__main__':
    unittest.main()

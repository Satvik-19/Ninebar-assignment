"""Generation configuration defaults to replay without a key."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from app.generation.config import load_settings


class ConfigTest(unittest.TestCase):
    def test_default_replay_and_local_settings(self):
        with tempfile.TemporaryDirectory() as d,patch.dict('os.environ',{},clear=True):
            path=Path(d)/'.env'
            self.assertTrue(load_settings(path)['replay'])
            self.assertEqual(load_settings(path)['model'],'gemini-3.5-flash-lite')
            path.write_text('GEMINI_MODEL=example\nGEMINI_API_KEY=example-key\n',encoding='utf-8')
            settings=load_settings(path)
            self.assertEqual(settings['model'],'example');self.assertTrue(settings['replay'])

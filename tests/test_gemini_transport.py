"""Gemini transport uses header credentials and bounded transient retries."""
import io
import json
import unittest
from unittest.mock import patch
from urllib.error import HTTPError
from app.generation.gemini import GeminiTransport


class GeminiTransportTest(unittest.TestCase):
    def test_header_key_and_response(self):
        payload=json.dumps({'candidates':[{'content':{'parts':[{'text':'ok'}]}}]}).encode()
        with patch('app.generation.gemini.urlopen',return_value=io.BytesIO(payload)) as call:
            self.assertEqual(GeminiTransport('secret',retries=0)('gemini-model',{'temperature':0},'hello'),'ok')
            request=call.call_args.args[0]
            self.assertNotIn('secret',request.full_url)
            self.assertEqual(request.get_header('X-goog-api-key'),'secret')

    def test_rate_limit_retries_are_bounded(self):
        error=HTTPError('https://example.test',429,'rate limited',{},None)
        with patch('app.generation.gemini.urlopen',side_effect=error) as call, patch('app.generation.gemini.time.sleep'):
            with self.assertRaises(ConnectionError):GeminiTransport('secret',retries=1)('model',{},'hello')
            self.assertEqual(call.call_count,2)

"""Record/replay is deterministic and replay never invokes the transport."""
import tempfile
import unittest
from pathlib import Path
from app.generation.cache import LLMCache, ReplayCacheMiss, cache_key


class CacheTest(unittest.TestCase):
    def test_key_is_canonical_and_sensitive(self):
        a=cache_key('model',{'temperature':0,'max_tokens':32},'prompt')
        self.assertEqual(a,cache_key('model',{'max_tokens':32,'temperature':0},'prompt'))
        self.assertNotEqual(a,cache_key('model',{'temperature':1,'max_tokens':32},'prompt'))
        self.assertNotEqual(a,cache_key('model',{'temperature':0,'max_tokens':32},'other'))
        self.assertNotEqual(a,cache_key('other',{'temperature':0,'max_tokens':32},'prompt'))

    def test_record_then_replay_without_network(self):
        with tempfile.TemporaryDirectory() as d:
            calls=[]
            live=LLMCache(Path(d),replay=False,transport=lambda *args:(calls.append(args) or 'response'))
            self.assertEqual(live.call('m',{'temperature':0},'question'),'response')
            def forbidden(*args):raise AssertionError('replay called network')
            replay=LLMCache(Path(d),replay=True,transport=forbidden)
            self.assertEqual(replay.call('m',{'temperature':0},'question'),'response')
            self.assertTrue(replay.last_was_cache_hit)
            self.assertEqual(len(calls),1)
            with self.assertRaisesRegex(ReplayCacheMiss,'cache miss'):
                replay.call('m',{'temperature':0},'missing')

    def test_explicit_refresh_records_a_new_live_response(self):
        with tempfile.TemporaryDirectory() as d:
            first=LLMCache(Path(d),replay=False,transport=lambda *args:'old')
            first.call('m',{},'p')
            refresh=LLMCache(Path(d),replay=False,transport=lambda *args:'new',refresh=True)
            self.assertEqual(refresh.call('m',{},'p'),'new')
            self.assertEqual(LLMCache(Path(d),replay=True).call('m',{},'p'),'new')
            with self.assertRaises(ValueError):LLMCache(Path(d),replay=True,refresh=True)

    def test_secret_parameters_are_rejected_before_recording(self):
        with tempfile.TemporaryDirectory() as d:
            cache=LLMCache(Path(d),replay=False,transport=lambda *args:'response')
            with self.assertRaises(ValueError):cache.call('m',{'api_key':'secret'},'p')
            self.assertEqual(list(Path(d).iterdir()),[])

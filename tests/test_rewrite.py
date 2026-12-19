import tempfile
import unittest
from pathlib import Path

from app.conversation.rewrite import rewrite_query, rule_based_rewrite, rule_based_result, PROMPT, PROMPT_V2, ENTITY_INSTRUCTION
from app.generation.cache import LLMCache, ReplayCacheMiss


class RewriteTest(unittest.TestCase):
    def test_v2_adds_only_approved_instruction_and_keeps_v1_separate(self):
        self.assertEqual(PROMPT_V2, PROMPT + '\n' + ENTITY_INSTRUCTION)
        with tempfile.TemporaryDirectory() as directory:
            seen = []
            cache = LLMCache(directory, replay=False, transport=lambda m,p,text: (seen.append(text) or 'query'))
            history = [{'q':'What is model A?', 'a':'A.'}]
            rewrite_query('What about B?', history, cache, 'model', prompt_version=1)
            rewrite_query('What about B?', history, cache, 'model', prompt_version=2)
            self.assertEqual(len(seen), 2)
            self.assertEqual(seen[1], seen[0].replace(PROMPT, PROMPT_V2, 1))

    def test_v2_is_default_and_v1_remains_explicitly_available(self):
        with tempfile.TemporaryDirectory() as directory:
            seen = []
            cache = LLMCache(directory, replay=False, transport=lambda m,p,text: (seen.append(text) or 'query'))
            history = [{'q':'What is model A?', 'a':'A.'}]
            rewrite_query('What about B?', history, cache, 'model')
            self.assertTrue(seen[0].startswith(PROMPT_V2))
    def test_no_history_keeps_question_without_calling_model(self):
        with tempfile.TemporaryDirectory() as directory:
            cache = LLMCache(Path(directory), replay=True)
            result = rewrite_query('What is the voltage?', [], cache, 'model')
            self.assertEqual(result.query, 'What is the voltage?')
            self.assertEqual(result.source, 'original_no_history')

    def test_record_and_replay_contextual_rewrite_with_last_four_turns(self):
        history = [{'q': f'Previous {i}?', 'a': f'Answer {i}'} for i in range(6)]
        with tempfile.TemporaryDirectory() as directory:
            calls = []
            def transport(model, params, prompt):
                calls.append(prompt)
                return 'Which cable supports device B?'
            live = LLMCache(directory, replay=False, transport=transport)
            result = rewrite_query('What about device B?', history, live, 'model')
            self.assertEqual(result.query, 'Which cable supports device B?')
            self.assertEqual(result.source, 'rewrite_live')
            self.assertNotIn('Previous 1?', calls[0])
            self.assertIn('Previous 2?', calls[0])
            replay = LLMCache(directory, replay=True, transport=lambda *a: self.fail('network called'))
            self.assertEqual(rewrite_query('What about device B?', history, replay, 'model').query, result.query)
            with self.assertRaises(ReplayCacheMiss):
                rewrite_query('Another question?', history, replay, 'model')

    def test_malformed_and_unavailable_return_original_with_distinct_reasons(self):
        history = [{'q': 'Which device?', 'a': 'Device A'}]
        with tempfile.TemporaryDirectory() as directory:
            malformed = LLMCache(Path(directory) / 'bad', replay=False, transport=lambda *a: '\n')
            result = rewrite_query('What about it?', history, malformed, 'model')
            self.assertEqual((result.query, result.source, result.fallback_reason),
                             ('What about it?', 'original_fallback', 'malformed_rewrite'))
            def unavailable(*args):
                raise TimeoutError('timeout')
            live = LLMCache(Path(directory) / 'down', replay=False, transport=unavailable)
            result = rewrite_query('What about it?', history, live, 'model')
            self.assertEqual(result.fallback_reason, 'rewrite_unavailable')
            for output in ('{}', 'first line\nsecond line', '```query```'):
                bad = LLMCache(Path(directory) / str(len(output)), replay=False, transport=lambda *a, value=output: value)
                self.assertEqual(rewrite_query('What about it?', history, bad, 'model').fallback_reason, 'malformed_rewrite')

    def test_live_session_and_teacher_forced_history_serialize_identically(self):
        with tempfile.TemporaryDirectory() as directory:
            cache = LLMCache(directory, replay=False, transport=lambda *a: 'Standalone query')
            teacher = [{'q': 'What is A?', 'a': 'A value'}]
            live = [{'question': 'What is A?', 'answer': 'A value', 'retrieved_chunk_ids': ['x']}]
            self.assertEqual(rewrite_query('What about B?', teacher, cache, 'model').source, 'rewrite_live')
            self.assertEqual(rewrite_query('What about B?', live, cache, 'model').source, 'rewrite_cached')

    def test_offline_entity_replacement_retains_requested_attribute(self):
        history = [{'q': 'Which connector does device A use?', 'a': 'A connector'}]
        self.assertEqual(rule_based_rewrite('What about device B?', history), 'Which connector does device B use?')

    def test_offline_pronouns_and_omitted_entity(self):
        history = [{'q': 'What is the weight of AuroraCam 2?', 'a': 'Ten grams.'}]
        self.assertEqual(rule_based_rewrite('How much does it cost?', history), 'How much does AuroraCam 2 cost?')
        self.assertEqual(rule_based_rewrite('And its width?', history), 'And AuroraCam 2 width?')
        self.assertEqual(rule_based_rewrite('And the width?', history), 'And the width of AuroraCam 2?')

    def test_offline_same_product_revision_and_ambiguous_reference(self):
        history = [{'q': 'Which sensor is in newer AuroraCam 2 boards?', 'a': 'Sensor X.'}]
        self.assertEqual(rule_based_rewrite('What sensor did older ones use?', history),
                         'What sensor did older AuroraCam 2 use?')
        ambiguous = [{'q':'Compare AuroraCam 2 and BorealisCam 3.', 'a':'Both record video.'}]
        self.assertEqual(rule_based_rewrite('How much does it weigh?', ambiguous), 'How much does it weigh?')

    def test_offline_standalone_topic_switch_empty_and_four_turn_window(self):
        history = [{'q':'How wide is device A?', 'a':'Ten units.'}]
        for q in ('How do I configure a network?', 'What is the width of device B?'):
            self.assertEqual(rule_based_rewrite(q, history), q)
        self.assertEqual(rule_based_rewrite('How wide is it?', []), 'How wide is it?')
        no_recent_entity = history + [{'q':'Why?', 'a':'unknown'}] * 4
        self.assertEqual(rule_based_rewrite('How wide is it?', no_recent_entity), 'How wide is it?')
        self.assertEqual(rule_based_rewrite('How wide is it?', history), rule_based_rewrite('How wide is it?', history))

    def test_compound_model_identity_is_preserved(self):
        history = [{'q':'Which sensor does the Nova Camera Module 8 use?', 'a':'Sensor A'}]
        result = rule_based_result('What sensor did the older ones use?', history)
        self.assertIn('Nova Camera Module 8', result.query)
        self.assertEqual(result.source, 'rule_resolved')

    def test_unresolved_contextual_followup_has_explicit_augmentation(self):
        history = [{'q':'What storage sizes does Nova Module 8 offer?', 'a':'Several.'}]
        result = rule_based_result('How can I identify which one?', history)
        self.assertEqual(result.source, 'rule_augmented')
        self.assertEqual(result.fallback_reason, 'unresolved_context')
        self.assertIn('How can I identify which one?', result.query)
        self.assertIn('Nova Module 8', result.query)

    def test_ambiguity_or_topic_switch_never_augments(self):
        history = [{'q':'Compare Nova Module 8 and Vega Module 9.', 'a':'Both support video.'}]
        result = rule_based_result('How heavy is it?', history)
        self.assertEqual((result.query, result.source), ('How heavy is it?', 'rule_original'))
        history = [{'q':'What does Nova Module 8 weigh?', 'a':'One unit.'}]
        result = rule_based_result('How do I configure a network?', history)
        self.assertEqual((result.query, result.source), ('How do I configure a network?', 'rule_original'))

    def test_transport_receives_only_previous_turns_and_current_question(self):
        with tempfile.TemporaryDirectory() as directory:
            prompts = []
            def transport(model, params, prompt):
                prompts.append(prompt)
                return 'How do I configure device B with IPv6?'
            cache = LLMCache(directory, replay=False, transport=transport)
            result = rewrite_query('What about B?', [{'q': 'How do I configure device A with IPv6?', 'a': 'Prior answer'}], cache, 'model')
            self.assertEqual(result.query, 'How do I configure device B with IPv6?')
            self.assertIn('How do I configure device A with IPv6?', prompts[0])
            self.assertIn('What about B?', prompts[0])
            self.assertNotIn('evidence_snippets', prompts[0])
            self.assertNotIn('expected_facts', prompts[0])

    def test_recorded_rewrite_behaviors_pass_through_cache_boundary(self):
        cases = [
            ('How wide is it?', 'How wide is device A?'),
            ('And its height?', 'What is the height of device A?'),
            ('What about device B?', 'What is the width of device B?'),
            ('How do I configure networking?', 'How do I configure networking?'),
            ('What colour is the enclosure?', 'What colour is the enclosure?'),
        ]
        history = [{'q':'How wide is device A?', 'a':'Ten units.'}]
        with tempfile.TemporaryDirectory() as directory:
            for i, (question, recorded) in enumerate(cases):
                cache = LLMCache(Path(directory) / str(i), replay=False, transport=lambda *args, value=recorded: value)
                self.assertEqual(rewrite_query(question, history, cache, 'model').query, recorded)


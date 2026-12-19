import unittest

from app.conversation.session import SessionStore


class SessionTest(unittest.TestCase):
    def test_sessions_are_isolated_and_copied(self):
        store = SessionStore()
        ids = ['page:section:001']
        store.append_turn('one', 'Question?', 'Answer', 'Query', ids)
        ids.append('changed')
        history = store.history('one')
        history[0]['retrieved_chunk_ids'].append('changed again')
        self.assertEqual(store.history('one')[0]['retrieved_chunk_ids'], ['page:section:001'])
        self.assertEqual(store.history('two'), [])

    def test_history_retains_only_latest_four_and_rejects_invalid_ids(self):
        store = SessionStore()
        for i in range(6):
            store.append_turn('one', str(i), 'answer', 'query', [])
        self.assertEqual([turn['question'] for turn in store.history('one')], ['2', '3', '4', '5'])
        with self.assertRaises(ValueError):
            store.history('  ')


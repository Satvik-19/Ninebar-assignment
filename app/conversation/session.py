"""Session-scoped completed turns, limited to the four most recent."""
from copy import deepcopy


class SessionStore:
    def __init__(self):
        self._sessions = {}

    @staticmethod
    def _validate(session_id):
        if not isinstance(session_id, str) or not session_id.strip():
            raise ValueError('Session ID must be a nonempty string')

    def history(self, session_id):
        self._validate(session_id)
        return deepcopy(self._sessions.get(session_id, []))

    def append_turn(self, session_id, question, answer, rewritten_query, retrieved_chunk_ids):
        self._validate(session_id)
        turn = deepcopy({'question': question, 'answer': answer, 'rewritten_query': rewritten_query,
                         'retrieved_chunk_ids': retrieved_chunk_ids})
        self._sessions.setdefault(session_id, []).append(turn)
        self._sessions[session_id] = self._sessions[session_id][-4:]

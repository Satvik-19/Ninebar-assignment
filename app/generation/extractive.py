"""Conservative extractive fallback: return cited excerpts or abstain."""
import re

STOP={'a','an','and','are','as','at','be','by','can','did','do','does','for','from','how','in','is','it','of','on','or','the','to','what','when','where','which','who','why','with','would','about'}


def words(text):
    return {w for w in re.findall(r'[a-z0-9]+',text.lower()) if w not in STOP}


def extract_answer(question,chunks):
    """A lexical match returns a quoted excerpt marked partial, not a verified answer."""
    requested=words(question)
    if not requested:return {'outcome':'abstain','answer':'I cannot determine an answer from the retrieved evidence.','missing':None}
    for i,chunk in enumerate(chunks,1):
        for sentence in re.split(r'(?<=[.!?])\s+|\n+',chunk.get('text','')):
            sentence=sentence.strip()
            if sentence and requested.issubset(words(sentence)):
                return {'outcome':'partial','answer':f'Excerpt: {sentence} [{i}]',
                        'missing':'The extractive fallback cannot verify whether this fully answers the question.'}
    return {'outcome':'abstain','answer':'I cannot determine an answer from the retrieved evidence.','missing':None}

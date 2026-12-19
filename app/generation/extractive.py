"""Conservative extractive fallback: return cited excerpts or abstain."""
import re

STOP={'a','an','and','are','as','at','be','by','can','did','do','does','for','from','how','in','is','it','of','on','or','the','to','what','when','where','which','who','why','with','would','about'}
STOP |= {'i','you','my','me','have','has','had','need','needs','should','get','buy','use','uses','used','much','many','give','tell','me','please','offer','offers','available','there','thereis'}


def words(text):
    return {w for w in re.findall(r'[a-z0-9]+',text.lower()) if w not in STOP}


def extract_answer_candidate(question,chunks):
    """Return a verbatim, cited excerpt only when all meaningful terms match.

    Headings may identify a device or subject; table headers and rows are kept
    together. This is lexical matching, not a semantic support guarantee.
    """
    requested=words(question)
    if not requested:return {'outcome':'abstain','answer':'I cannot determine an answer from the retrieved evidence.','missing':None}
    for i,chunk in enumerate(chunks,1):
        text=chunk.get('text','');blocks=[x.strip() for x in re.split(r'\n\s*\n',text) if x.strip()]
        if len(blocks)<2:continue
        heading=blocks[0]
        for block in blocks[1:]:
            if requested.issubset(words(heading+' '+block)) and words(block)&requested:
                return {'outcome':'partial','answer':f'Excerpt: {heading}\n\n{block} [{i}]',
                        'missing':'The extractive fallback cannot verify whether this fully answers the question.'}
    return {'outcome':'abstain','answer':'I cannot determine an answer from the retrieved evidence.','missing':None}


def extract_answer(question,chunks):
    """Select a verbatim evidence block only if the entity and attribute match.

    This conservative lexical check is not a semantic support judgment. It keeps
    the full qualifying paragraph (and any table header), labels it partial,
    and refuses to infer an entity or a missing constraint.
    """
    entity_pattern=r'\b(?:[A-Z][A-Za-z0-9-]*(?:\s+[A-Z][A-Za-z0-9-]*)*\s+\d+[A-Za-z]*(?:\s+[A-Z][a-z]+\s+[A-Z])?|[A-Z]{2,}\d+[A-Za-z]*)\b'
    entities=list(dict.fromkeys(re.findall(entity_pattern,question)))
    remainder=re.sub(entity_pattern,' ',question)
    noise=STOP|{'size','sizes','choice','choices','option','options','device','product','sets','set','line'}
    def tokens(text):
        out=set()
        for word in re.findall(r'[a-z0-9_]+',text.lower()):
            if word in noise:continue
            if word.endswith('ited'):word=word[:-2]
            out.add(word)
        return out
    requested=tokens(remainder)
    if not requested:return {'outcome':'abstain','answer':'I cannot determine an answer from the retrieved evidence.','missing':None}
    for i,chunk in enumerate(chunks,1):
        blocks=[x.strip() for x in re.split(r'\n\s*\n',chunk.get('text','')) if x.strip()]
        if len(blocks)<2:continue
        heading,opening=blocks[0],blocks[1]
        for block in blocks[1:]:
            missing=requested-tokens(block)
            # An explicitly stated official recommendation may qualify a
            # following recommendation table; keep both verbatim together.
            use_opening=(missing=={'official'} and '|' in block and 'official' in tokens(opening)
                         and bool((requested-{'official'}) & tokens(opening)))
            if missing and not use_opening:continue
            if re.search(r'\b(?:sizes?|capacities|how many|how much)\b',question,re.I) and not re.search(r'\d',block):continue
            if 'default' in requested and re.search(r'\b(?:example|sample)\b',block,re.I):continue
            # A separate identity-bearing introduction is included only when it
            # explicitly names the requested entity; incidental later mentions
            # cannot transfer specifications between devices.
            identity=heading+'\n'+opening
            anchored=all(re.search(r'(?<![A-Za-z0-9])'+re.escape(entity)+r'(?![A-Za-z0-9])',identity,re.I) for entity in entities)
            if entities and not anchored:
                # Only a table row can independently identify its subject;
                # incidental mentions in prose do not establish the topic.
                if '|' not in block or not all(re.search(r'(?<![A-Za-z0-9])'+re.escape(entity)+r'(?![A-Za-z0-9])',block,re.I) for entity in entities):continue
            excerpt=block
            if use_opening and opening!=block:excerpt=opening+'\n\n'+block
            if entities and not all(re.search(r'(?<![A-Za-z0-9])'+re.escape(entity)+r'(?![A-Za-z0-9])',heading+'\n'+block,re.I) for entity in entities):
                excerpt=opening+'\n\n'+block if opening!=block else block
            return {'outcome':'partial','answer':f'Excerpt: {heading}\n\n{excerpt} [{i}]',
                    'missing':'The extractive fallback cannot verify whether this fully answers the question.'}
    return {'outcome':'abstain','answer':'I cannot determine an answer from the retrieved evidence.','missing':None}

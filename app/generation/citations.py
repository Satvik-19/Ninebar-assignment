"""Validate numerical citation markers against the request's retrieved chunks."""
import re


def validate_citations(answer,chunks,outcome):
    """Return sanitized text, source mappings, and explicit citation issues."""
    issues=[];sources={}
    def flag(name):
        if name not in issues:issues.append(name)
    def replace(match):
        text=match.group();inside=text[1:-1]
        if not re.fullmatch(r'[1-9][0-9]*',inside):
            flag('malformed_citation');return ''
        number=int(inside)
        if number>len(chunks):
            flag('unretrieved_citation');return ''
        chunk=chunks[number-1]
        if not isinstance(chunk.get('chunk_id'),str) or not chunk['chunk_id']:
            flag('unretrieved_citation');return ''
        sources[number]={'marker':text,'chunk_id':chunk['chunk_id'],'doc':chunk.get('doc'),
                         'url':chunk.get('url'),'heading_path':chunk.get('heading_path',[])}
        return text
    clean=re.sub(r'\[[^\]]*\]',replace,answer)
    remainder=re.sub(r'\[[1-9][0-9]*\]', '', clean)
    if '[' in remainder or ']' in remainder:
        flag('malformed_citation');clean=clean.replace('[','').replace(']','')
        # A nested malformed marker cannot leave a silently accepted source.
        sources={}
    if outcome in ('answer','partial') and not sources:flag('missing_citation')
    return {'answer':clean,'citations':[sources[n] for n in sorted(sources)],'issues':issues}

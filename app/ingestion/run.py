"""Ingest the frozen snapshot into readable chunks and embedded Qdrant."""
import json
from pathlib import Path

from fastembed import TextEmbedding
from tokenizers import Tokenizer

from app.ingestion.chunker import parse_and_chunk
from app.retrieval.vector_store import VectorStore
from scripts.verify_snapshot import verify_page

ROOT = Path(__file__).resolve().parents[2]
MODEL = 'BAAI/bge-small-en-v1.5'


def ingest(root=ROOT):
    manifest=json.loads((root/'data/manifest.json').read_text(encoding='utf-8'))
    if manifest.get('status') != 'DECIDED':
        raise ValueError('Corpus must be frozen before ingestion')
    for page in manifest['pages']:
        result=verify_page(page,root)
        if result['errors']:
            raise ValueError('Snapshot verification failed for '+page['title']+': '+', '.join(result['errors']))
    cache=root/'.model-cache'
    cached=any((snapshot/'tokenizer.json').is_file() for snapshot in cache.glob('models--qdrant--bge-small-en-v1.5-onnx-q/snapshots/*'))
    model=TextEmbedding(MODEL,cache_dir=str(cache),threads=2,local_files_only=cached)
    configured_limit=model.model.tokenizer.truncation['max_length']
    if configured_limit > 512:
        raise ValueError('Unexpected model context limit')
    tokenizer=Tokenizer.from_str(model.model.tokenizer.to_str())
    tokenizer.no_truncation();tokenizer.no_padding()
    pages=[];chunks=[]
    for page in manifest['pages']:
        result=parse_and_chunk((root/page['path']).read_text(encoding='utf-8'),page,tokenizer,limit=configured_limit)
        for chunk in result['chunks']:
            count=len(tokenizer.encode(chunk['text']).ids)
            if count>configured_limit:
                raise ValueError('Chunk exceeds embedding context: '+chunk['chunk_id'])
            chunk['token_count']=count
            chunk['embedding_revision']=Path(model.model._model_dir).name
        pages.append((page,result));chunks.extend(result['chunks'])
    if len({chunk['chunk_id'] for chunk in chunks}) != len(chunks):
        raise ValueError('Duplicate chunk IDs')
    store=VectorStore(root/'.qdrant')
    try:
        for i in range(0,len(chunks),32):
            batch=chunks[i:i+32]
            changed=store.changed(batch)
            if changed:
                vectors=list(model.embed([c['text'] for c in changed],batch_size=32))
                store.upsert(changed,vectors)
        store.remove_stale(chunks)
        points=store.count()
        if points != len(chunks):
            raise ValueError('Stored point count does not match chunks')
    finally:
        store.close()
    output=root/'data/parsed';output.mkdir(parents=True,exist_ok=True)
    for page,result in pages:
        filename=Path(page['url']).stem+'.md'
        text='# '+page['title']+'\n\n'
        for chunk in result['chunks']:
            text+='## '+chunk['chunk_id']+'\n\n'+chunk['text']+'\n\n'
        (output/filename).write_text(text,encoding='utf-8',newline='\n')
    print('Page | chunks | tables in ranges | merged tables | nested tables | short chunks (<50 tokens) | exceptions')
    for page,result in pages:
        short=sum(c['token_count']<50 for c in result['chunks'])
        print(f"{page['title']} | {len(result['chunks'])} | {result['tables']} | {result['span_tables']} | {result['nested_tables']} | {short} | {len(result['exceptions'])}")
        for exception in result['exceptions']:
            print('  exception:',exception['type'],'|',exception['heading'])
    print(f'Total chunks: {len(chunks)}; Qdrant points: {points}; under 50 tokens: {sum(c["token_count"]<50 for c in chunks)}; model limit: {configured_limit}')
    if len(chunks)<250:
        print('Below 250: stop and ask the human before applying the pre-registered fallback.')
    elif len(chunks)>600:
        print('Above approximately 600: boundaries remain frozen; report the count to the human.')
    return {'chunks':chunks,'pages':pages,'points':points}


if __name__=='__main__':
    ingest()

"""Row A: dense search over the original question, with no rewrite or LLM."""
from time import perf_counter


class DenseRetriever:
    """Embed the supplied query exactly once, then search the vector store."""
    def __init__(self,embedder,store):
        self.embedder=embedder
        self.store=store

    def retrieve(self,question,k):
        if not isinstance(question,str) or not question.strip():
            raise ValueError('Question must not be empty')
        if type(k) is not int or k<1:
            raise ValueError('k must be a positive integer')
        start=perf_counter()
        vector=next(iter(self.embedder.embed([question])))
        embedded=perf_counter()
        points=self.store.search(vector,k)
        searched=perf_counter()
        chunks=[{**point.payload,'score':point.score} for point in points[:k]]
        return {'chunks':chunks,'latency_ms':{'embed':(embedded-start)*1000,'search':(searched-embedded)*1000}}

    def close(self):
        self.store.close()


def open_local_baseline(root):
    """Open only cached embeddings and the existing embedded index, offline."""
    from fastembed import TextEmbedding
    from app.retrieval.vector_store import VectorStore
    cache=root/'.model-cache'
    index=root/'.qdrant'
    if not (index/'meta.json').is_file():
        raise FileNotFoundError('Local index missing; run make ingest first')
    embedder=TextEmbedding('BAAI/bge-small-en-v1.5',cache_dir=str(cache),threads=2,local_files_only=True)
    return DenseRetriever(embedder,VectorStore(index))

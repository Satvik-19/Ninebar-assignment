"""Check local vector-store idempotence and collection distance."""
import importlib.util
import tempfile
import unittest


@unittest.skipUnless(importlib.util.find_spec('qdrant_client'), 'qdrant-client not installed')
class VectorStoreTest(unittest.TestCase):
    def test_repeat_ingest_keeps_count_and_cosine(self):
        from qdrant_client import models
        from app.retrieval.vector_store import VectorStore
        with tempfile.TemporaryDirectory() as directory:
            store=VectorStore(directory,dimension=3)
            try:
                chunks=[{'chunk_id':'page:section:001','text':'fact one','content_hash':'a','embedding_revision':'v1'}, {'chunk_id':'page:section:002','text':'fact two','content_hash':'b','embedding_revision':'v1'}]
                vectors=[[1,0,0],[0,1,0]]
                store.upsert(chunks,vectors)
                store.upsert(chunks,vectors)
                self.assertEqual(store.count(),2)
                self.assertEqual(store.changed(chunks),[])
                changed=dict(chunks[0],embedding_revision='v2')
                self.assertEqual(store.changed([changed]),[changed])
                store.remove_stale(chunks[:1])
                self.assertEqual(store.count(),1)
                store.upsert(chunks,vectors)
                self.assertEqual(store.client.get_collection(store.collection).config.params.vectors.distance,models.Distance.COSINE)
                self.assertEqual(store.search([1,0,0],1)[0].payload['chunk_id'],'page:section:001')
            finally:
                store.close()

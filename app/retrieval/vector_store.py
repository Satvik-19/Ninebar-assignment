"""Persistent cosine vector store with stable IDs and idempotent upserts."""
from uuid import NAMESPACE_URL, uuid5

from qdrant_client import QdrantClient, models


class VectorStore:
    """Expose the same upsert/search boundary for local and server clients."""
    def __init__(self, path, collection='raspberry_pi', dimension=384, client=None):
        self.client = client or QdrantClient(path=str(path))
        self.collection = collection
        if not self.client.collection_exists(collection):
            self.client.create_collection(collection_name=collection, vectors_config=models.VectorParams(size=dimension, distance=models.Distance.COSINE))
        params = self.client.get_collection(collection).config.params.vectors
        if not isinstance(params, models.VectorParams) or params.distance != models.Distance.COSINE or params.size != dimension:
            raise ValueError('Existing collection must use the expected dimension and cosine distance')

    def upsert(self, chunks, vectors):
        if len(chunks) != len(vectors):
            raise ValueError('Each chunk needs one vector')
        points = [models.PointStruct(id=str(uuid5(NAMESPACE_URL, c['chunk_id'])), vector=list(map(float,v)), payload=c)
                  for c,v in zip(chunks,vectors)]
        if points:
            self.client.upsert(collection_name=self.collection, points=points, wait=True)

    def changed(self, chunks):
        ids = [str(uuid5(NAMESPACE_URL, c['chunk_id'])) for c in chunks]
        records = self.client.retrieve(self.collection, ids=ids, with_payload=True, with_vectors=False)
        existing = {str(record.id): record.payload for record in records}
        return [chunk for chunk, point_id in zip(chunks, ids)
                if point_id not in existing or existing[point_id].get('content_hash') != chunk['content_hash']
                or existing[point_id].get('embedding_revision') != chunk['embedding_revision']]

    def remove_stale(self, chunks):
        expected = {str(uuid5(NAMESPACE_URL, chunk['chunk_id'])) for chunk in chunks}
        stale = []
        offset = None
        while True:
            records, offset = self.client.scroll(self.collection, limit=256, offset=offset, with_payload=False, with_vectors=False)
            stale.extend(record.id for record in records if str(record.id) not in expected)
            if offset is None:
                break
        if stale:
            self.client.delete(self.collection, points_selector=models.PointIdsList(points=stale), wait=True)

    def search(self, query_vec, k, filters=None):
        return self.client.query_points(collection_name=self.collection, query=list(map(float,query_vec)), limit=k, query_filter=filters, with_payload=True).points

    def count(self):
        return self.client.count(collection_name=self.collection, exact=True).count

    def close(self):
        self.client.close()

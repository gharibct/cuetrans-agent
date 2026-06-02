from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams, Distance

from app.config import QDRANT_HOST, QDRANT_PORT, COLLECTION_NAME, VECTOR_SIZE

client = QdrantClient(
    host=QDRANT_HOST,
    port=QDRANT_PORT
)


def ensure_collection():
    collections = client.get_collections().collections
    existing = [c.name for c in collections]

    if COLLECTION_NAME not in existing:
        client.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=VectorParams(
                size=VECTOR_SIZE,
                distance=Distance.COSINE
            )
        )

    return client
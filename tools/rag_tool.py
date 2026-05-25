from qdrant_client import QdrantClient
from qdrant_client.models import (
    VectorParams,
    Distance,
    PointStruct
)

client = QdrantClient(":memory:")

COLLECTION_NAME = "research_papers"


def create_collection():

    client.recreate_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=VectorParams(
            size=384,
            distance=Distance.COSINE
        )
    )


def store_embedding(idx, embedding, text):

    client.upsert(
        collection_name=COLLECTION_NAME,
        points=[
            PointStruct(
                id=idx,
                vector=embedding,
                payload={
                    "text": text
                }
            )
        ]
    )
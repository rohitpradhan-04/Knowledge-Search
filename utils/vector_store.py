# utils/vector_store.py
from langchain_community.vectorstores import Qdrant
from langchain_community.embeddings import FastEmbedEmbeddings
from config import Config


def setup_vector_store(chunks, collection_name=None):
    # Lightweight CPU-friendly embeddings (avoids large GPU dependencies)
    embeddings = FastEmbedEmbeddings(
        model_name="BAAI/bge-small-en-v1.5",
    )

    collection = collection_name or Config.COLLECTION_NAME

    if Config.QDRANT_URL == ":memory:":
        vector_store = Qdrant.from_documents(
            chunks,
            embeddings,
            location=":memory:",
            collection_name=collection,
            batch_size=Config.QDRANT_BATCH_SIZE,
        )
    else:
        vector_store = Qdrant.from_documents(
            chunks,
            embeddings,
            collection_name=collection,
            batch_size=Config.QDRANT_BATCH_SIZE,
            url=Config.QDRANT_URL,
            api_key=Config.QDRANT_API_KEY,
            timeout=Config.QDRANT_TIMEOUT,
            prefer_grpc=True,
        )

    return vector_store
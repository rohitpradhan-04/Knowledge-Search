import os

class Config:
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    QDRANT_URL = os.getenv("QDRANT_URL", ":memory:")
    QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")
    QDRANT_TIMEOUT = int(float(os.getenv("QDRANT_TIMEOUT", "60")))
    QDRANT_BATCH_SIZE = int(os.getenv("QDRANT_BATCH_SIZE", "64"))
    COLLECTION_NAME = "knowledge_base"
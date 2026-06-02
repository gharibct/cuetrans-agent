import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

QDRANT_HOST = os.getenv("QDRANT_HOST", "localhost")
QDRANT_PORT = int(os.getenv("QDRANT_PORT", "6333"))

REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
REDIS_PORT = int(os.getenv("REDIS_PORT", "6379"))

EMBEDDING_MODEL = "text-embedding-3-small"
COLLECTION_NAME = "tool_registry"
VECTOR_SIZE = 1536

PRODUCT_CODE = os.getenv("PRODUCT_CODE", "SJMS")
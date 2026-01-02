import chromadb
from config.settings import settings
from app_logging.logger import get_logger

import os
os.environ["ANONYMIZED_TELEMETRY"] = "false"

logger = get_logger("ChromaDB")

client = chromadb.PersistentClient(path=settings.CHROMA_DIR)

def get_collection(name: str = "documents"):
    try:
        return client.get_or_create_collection(name)
    except Exception as e:
        logger.exception("Failed to get ChromaDB collection")
        raise
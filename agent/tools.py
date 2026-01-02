from vectorstore.chromadb_store import get_collection
from embeddings.embedder import embed
from llm.groq_client import generate
from app_logging.logger import get_logger


logger = get_logger("AgentTools")

# -----------------------------
# Retrieval Tool (RAG)
# -----------------------------
def retrieve_docs(question: str) -> list[str]:
    try:
        collection = get_collection()
        vector = embed([question])[0]

        results = collection.query(
            query_embeddings=[vector],
            n_results=3
        )

        if not results or not results.get("documents"):
            return []

        return results["documents"][0]

    except Exception:
        logger.exception("Document retrieval failed")
        return []

# -----------------------------
# Summarization Tool
# -----------------------------
def summarize(text: str) -> str:
    prompt = """
Summarize the following content into clear, professional bullet points.
"""
    return generate(prompt, text)

# -----------------------------
# LinkedIn Post Generator Tool
# -----------------------------
def generate_linkedin_post(text: str) -> str:
    prompt = """
Write a professional LinkedIn post (5–7 sentences):
- Clear insight
- Professional tone
- End with an engagement question
- Add relevant hashtags
"""
    return generate(prompt, text)

def get_all_docs() -> list[str]:
    collection = get_collection()

    results = collection.get(
        include=["documents"]
    )

    if not results or not results.get("documents"):
        return []

    return results["documents"]
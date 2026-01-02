from ingestion.ingest_text import ingest_text
from embeddings.embedder import embed
from vectorstore.chromadb_store import get_collection

def main():
    text = ingest_text("data/sample.txt")

    collection = get_collection()
    embedding = embed([text])[0]

    collection.add(
        documents=[text],
        embeddings=[embedding],
        ids=["doc-1"]
    )

    print("✅ Data ingested successfully")

if __name__ == "__main__":
    main()
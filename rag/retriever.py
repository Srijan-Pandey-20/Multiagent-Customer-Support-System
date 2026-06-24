"""
rag/retriever.py
Handles ChromaDB client setup, one-time ingestion of FAQ data,
and similarity-search retrieval used by the Resolution Agent.
"""

import chromadb
from chromadb.utils import embedding_functions
from data.faq_data import faq_data

client = chromadb.PersistentClient(path="./db/chroma")

embed_fn = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name="all-MiniLM-L6-v2"
)

collection = client.get_or_create_collection(
    name="faq",
    embedding_function=embed_fn
)


def ingest_faqs():
    existing_count = collection.count()
    if existing_count > 0:
        print(f"Collection already has {existing_count} documents. Skipping ingestion.")
        return

    collection.add(
        documents=[item["text"] for item in faq_data],
        ids=[item["id"] for item in faq_data],
        metadatas=[{"category": item["category"]} for item in faq_data],
    )
    print(f"Ingested {len(faq_data)} FAQ documents into ChromaDB.")

def retrieve_context(query: str, category: str = None, k: int = 3) -> str:
    valid_categories = ["Technical", "Billing", "General"]

    if category:
        category = category.strip()
        if category not in valid_categories:
            category = None

    where_filter = {"category": category} if category else None

    results = collection.query(
        query_texts=[query],
        n_results=k,
        where=where_filter,
        include=["documents", "distances"]
    )

    docs = results["documents"][0]
    distances = results["distances"][0]

    # Lower distance = more similar. Threshold needs empirical tuning.
    RELEVANCE_THRESHOLD = 0.6  # placeholder — needs testing against your actual data
    relevant_docs = [doc for doc, dist in zip(docs, distances) if dist < RELEVANCE_THRESHOLD]

    if not relevant_docs:
        return "No relevant FAQ context found."

    return "\n\n".join(relevant_docs)

if __name__ == "__main__":
    ingest_faqs()
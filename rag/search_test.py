import chromadb
from chromadb.utils import embedding_functions
from pathlib import Path

DB_DIR = Path("chroma_db")

embedding_function = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name="all-MiniLM-L6-v2"
)

# ✅ MUST use PersistentClient here too
client = chromadb.PersistentClient(
    path=str(DB_DIR)
)

collection = client.get_or_create_collection(
    name="drone_documents",
    embedding_function=embedding_function
)

print("📦 Documents in DB:", collection.count())

query = "What are DGCA rules for drones in India?"

results = collection.query(
    query_texts=[query],
    n_results=3
)

print("\n🔍 Top Results:\n")

if not results["documents"][0]:
    print("❌ No documents returned")
else:
    for doc, meta in zip(results["documents"][0], results["metadatas"][0]):
        print(f"Source: {meta['source']}")
        print(doc)
        print("-" * 50)

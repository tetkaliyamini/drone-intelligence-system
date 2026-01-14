import chromadb
from chromadb.utils import embedding_functions
from pathlib import Path
from llm.generator import generate_answer

DB_DIR = Path("chroma_db")

embedding_function = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name="all-MiniLM-L6-v2"
)

client = chromadb.PersistentClient(path=str(DB_DIR))

collection = client.get_or_create_collection(
    name="drone_documents",
    embedding_function=embedding_function
)

def ask_question(question: str, top_k: int = 3):
    results = collection.query(
        query_texts=[question],
        n_results=top_k
    )

    docs = results["documents"][0]
    metas = results["metadatas"][0]

    context = "\n\n".join(docs)
    answer = generate_answer(question, context)

    return {
        "question": question,
        "answer": answer,
        "sources": list(set(m["source"] for m in metas))
    }

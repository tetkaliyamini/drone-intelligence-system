import chromadb
from chromadb.utils import embedding_functions
from pathlib import Path
import pandas as pd
import uuid

DATA_DIR = Path("data/raw")
DB_DIR = Path("chroma_db")

embedding_function = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name="all-MiniLM-L6-v2"
)

# ✅ CORRECT persistent client
client = chromadb.PersistentClient(
    path=str(DB_DIR)
)

collection = client.get_or_create_collection(
    name="drone_documents",
    embedding_function=embedding_function
)

def ingest_csv():
    for csv_file in DATA_DIR.glob("*.csv"):
        df = pd.read_csv(csv_file)
        for _, row in df.iterrows():
            collection.add(
                documents=[row.to_string()],
                metadatas=[{"source": csv_file.name}],
                ids=[str(uuid.uuid4())]
            )

def ingest_txt():
    for txt_file in DATA_DIR.glob("*.txt"):
        with open(txt_file, "r", encoding="utf-8") as f:
            collection.add(
                documents=[f.read()],
                metadatas=[{"source": txt_file.name}],
                ids=[str(uuid.uuid4())]
            )

if __name__ == "__main__":
    ingest_csv()
    ingest_txt()
    print("📦 Total documents in collection:", collection.count())

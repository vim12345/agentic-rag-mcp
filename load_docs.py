# Small script to add sample docs into Chroma collection.
from chromadb import Client
from chromadb.utils.embedding_functions import SentenceTransformerEmbeddingFunction
import os

embedding_func = SentenceTransformerEmbeddingFunction(model_name="all-MiniLM-L6-v2")
client = Client()
collection = client.create_collection(name="docs", embedding_function=embedding_func)

# Read sample docs from data/sample_docs
base = os.path.join(os.path.dirname(__file__), "data", "sample_docs")
docs = []
ids = []
for i, fname in enumerate(os.listdir(base), start=1):
    path = os.path.join(base, fname)
    with open(path, 'r', encoding='utf-8') as f:
        docs.append(f.read().strip())
        ids.append(f"doc{i}")

collection.add(documents=docs, ids=ids)
print(f"Added {len(docs)} documents to Chroma collection 'docs'.")

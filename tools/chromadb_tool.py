from mcp.tools import Tool
import chromadb
from chromadb.utils.embedding_functions import SentenceTransformerEmbeddingFunction

class ChromaTool(Tool):
    def __init__(self):
        super().__init__(name="document_search", description="Search over documents")
        # Create a local client (defaults). Adjust persistence settings as needed.
        self.client = chromadb.Client()
        # Use sentence-transformers mini LM. Make sure sentence-transformers is installed.
        self.embedding_func = SentenceTransformerEmbeddingFunction(model_name="all-MiniLM-L6-v2")
        # Create or get collection
        try:
            self.collection = self.client.get_collection(name="docs")
        except Exception:
            self.collection = self.client.create_collection(name="docs", embedding_function=self.embedding_func)

    def invoke(self, input_text: str) -> str:
        # Query top 3 results and return their text joined.
        results = self.collection.query(query_texts=[input_text], n_results=3)
        docs = results.get("documents", [[]])[0]
        if not docs:
            return "No documents found matching the query."
        return "\n\n".join(docs)

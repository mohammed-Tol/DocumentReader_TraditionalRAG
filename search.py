from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv
from vector_store import VectorStore
load_dotenv()

class RAGSearch:
    def __init__(self, persist_directory: str = "faiss_store", embedding_model: str = "all-MiniLM-L6-v2", chunk_size: int = 2000, chunk_overlap: int = 200):
        """
        Initialize the RAG search with a FAISS vector store and Groq model.
        """
        self.vector_store = VectorStore(persist_directory, embedding_model, chunk_size, chunk_overlap)
        faiss_path = os.path.join(persist_directory, "faiss.index")
        meta_path = os.path.join(persist_directory, "metadata.pk1")
        if not os.path.exists(faiss_path) or not os.path.exists(meta_path):
            print(f"[INFO] FAISS index or metadata not found. Please build the vector store first.")
        else:
            self.vector_store.load_index()
        self.groq_api_key = os.getenv("GROQ_API_KEY")
        self.chat_groq = ChatGroq(api_key=self.groq_api_key, model="llama-3.1-8b-instant")
        print(f"[INFO] Initialized RAGSearch with Groq model and FAISS vector store.")

    def search_and_summarize(self, query: str, top_k: int = 5) -> str:
        """
        Search the vector store and summarize the results using Groq.
        """
        results = self.vector_store.query(query, top_k)
        texts = [r["metadata"].get("text", "") for r in results if r["metadata"]]
        context = "\n\n".join(texts)
        if not context.strip():
            return "No relevant information found."
        
        prompt = f"Using the following context, answer the question:\n\nContext:\n{context}\n\nQuestion: {query}\n\nAnswer:"
        response = self.chat_groq.invoke(prompt)
        print(f"[INFO] Generated response from Groq.")
        return response.content
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
import chromadb
from chromadb.config import Settings
import uuid
import os
from typing import List, Dict, Any, Tuple
from sklearn.metrics.pairwise import cosine_similarity
from embedding import EmbeddingManager
import pickle

class VectorStore:
    def __init__(self, persist_directory: str = "faiss_store", embedding_model: str = "all-MiniLM-L6-v2", collection_name: str = "documents", chunk_size: int = 2000, chunk_overlap: int = 200):
        """
        Initialize the VectorStore with a specified collection name.

        Args:
            collection_name (str): The name of the vector store collection.
        """
        self.persist_directory = persist_directory
        os.makedirs(self.persist_directory, exist_ok=True)
        self.persist_directory = persist_directory
        self.collection_name = collection_name
        self.index = None
        self.metadata = []
        self.embedding_model = embedding_model
        self.model = SentenceTransformer(embedding_model)
        self.chunking_size = chunk_size
        self.chunking_overlap = chunk_overlap

    def build_document(self, documents: List[Any]):
        """
        Build the vector store from the provided documents.
        """

        embed_manager = EmbeddingManager(model_name=self.embedding_model, chunk_size=self.chunking_size, chunk_overlap=self.chunking_overlap)
        chunks = embed_manager.chuncking_decuments(documents)
        embeddings = embed_manager.generate_embeddings(chunks)
        metadata = [{'text': doc.page_content} for doc in chunks]
        self.add_embeddings(embeddings, metadata)
        self.save_index()

    def add_embeddings(self, embeddings: np.ndarray, metadatas: List[Any] = None):
        """
        Add embeddings and their metadata to the vector store.

        Args:
            embeddings (np.ndarray): The embeddings to add.
            metadata (List[Dict[str, Any]]): The metadata associated with each embedding.
        """
        if self.index is None:
            dimension = embeddings.shape[1]
            self.index = faiss.IndexFlatL2(dimension)
        
        self.index.add(embeddings)
        if metadatas:
                self.metadata.extend(metadatas)
        print(f"[INFO] Added {embeddings.shape[0]} vectors to Faiss index.")

    def save_index(self):
        faiss_path = os.path.join(self.persist_directory, "faiss.index")
        meta_path = os.path.join(self.persist_directory, "metadata.pk1")
        faiss.write_index(self.index, faiss_path)
        with open(meta_path, "wb") as f:
            pickle.dump(self.metadata, f)
        print(f"[INFO] Saved Faiss index to {faiss_path} and metadata to {meta_path}.")

    def load_index(self):
        faiss_path = os.path.join(self.persist_directory, "faiss.index")
        meta_path = os.path.join(self.persist_directory, "metadata.pk1")
        if os.path.exists(faiss_path) and os.path.exists(meta_path):
            self.index = faiss.read_index(faiss_path)
            with open(meta_path, "rb") as f:
                self.metadata = pickle.load(f)
            print(f"[INFO] Loaded Faiss index from {faiss_path} and metadata from {meta_path}.")
        else:
            raise FileNotFoundError("Faiss index or metadata file not found.")
        
    def search(self, query_embedding: np.ndarray, top_k: int = 5):
            D, I = self.index.search(query_embedding, top_k)
            results = []
            for idx, dist in zip(I[0], D[0]):
                meta = self.metadata[idx] if idx < len(self.metadata) else None
                results.append({"index": idx, "distance": dist, "metadata": meta})
            return results
        
    def query(self, query_text: str, top_k: int = 5):
        print(f"[INFO] Querying vector store for: '{query_text}'")
        query_emb = self.model.encode([query_text]).astype('float32')
        return self.search(query_emb, top_k=top_k)



        
        
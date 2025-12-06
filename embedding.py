from typing import List, Any
from langchain_text_splitters import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer
import numpy as np
from Data_loader import Load_document

class EmbeddingManager:
    def __init__(self, model_name: str = "all-MiniLM-L6-v2", chunk_size: int = 2000, chunk_overlap: int = 500):
        """
        Initialize the EmbeddingManager with a specified model and text splitter.

        Args:
            model_name (str): The name of the SentenceTransformer model to use.
            chunk_size (int): The size of each text chunk.
            chunk_overlap (int): The overlap size between text chunks.
        """
        self.model_name = model_name
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.model = SentenceTransformer(model_name)
        print(f"Loaded embedding model: {model_name}")

    def chuncking_decuments(self, documents: List[Any]) -> List[str]:
        """
        Split documents into smaller chunks.

        Args:
            documents (List[Any]): The list of documents to split.

        Returns:
            List[str]: A list of text chunks.
        """
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=self.chunk_size,
            chunk_overlap=self.chunk_overlap,
            length_function=len,
        )
        all_chunks = []
        
        all_chunks = text_splitter.split_documents(documents)
        return all_chunks
    
    def generate_embeddings(self, documents: List[str]) -> np.ndarray:
        """
        Generate embeddings for a list of texts.

        Args:
            texts (List[str]): The list of texts to embed.
            """
        texts = [doc.page_content for doc in documents]
        embeddings = self.model.encode(texts, show_progress_bar=True)
        print(f"[DEBUG] Generated embeddings shape: {embeddings.shape}")
        return embeddings
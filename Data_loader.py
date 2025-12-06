from pathlib import Path
import os
from typing import List, Any
from langchain_community.document_loaders import PyPDFLoader, TextLoader, CSVLoader
from langchain_community.document_loaders import Docx2txtLoader
from langchain_community.document_loaders.excel import UnstructuredExcelLoader
from langchain_community.document_loaders import JSONLoader

def Load_document(file_path: str) -> List[Any]:
    """
    Load a document based on its file extension.

    Args:
        file_path (str): The path to the document file.

    Returns:
        List[Any]: A list of loaded documents.
    """
    path = Path(file_path)
    ext = path.suffix.lower()

    if ext == ".pdf":
        loader = PyPDFLoader(file_path)
    elif ext == ".txt":
        loader = TextLoader(file_path)
    elif ext == ".csv":
        loader = CSVLoader(file_path)
    elif ext == ".docx":
        loader = Docx2txtLoader(file_path)
    elif ext in [".xls", ".xlsx"]:
        loader = UnstructuredExcelLoader(file_path)
    elif ext == ".json":
        loader = JSONLoader(file_path, jq_schema=".")  # Adjust jq_schema as needed
    else:
        raise ValueError(f"Unsupported file extension: {ext}")

    documents = loader.load()
    return documents
from langchain_community.embeddings import HuggingFaceEmbeddings
from typing import List
from config import config

# Initialize model once for efficiency
_model = HuggingFaceEmbeddings(model_name=config.EMBEDDING_MODEL)

def embed_chunks(chunks: List[str]):
    """Generates embeddings for a list of text chunks."""
    return _model.embed_documents(chunks)

def embed_query(query: str):
    """Generates an embedding for a single query string."""
    return _model.embed_query(query)

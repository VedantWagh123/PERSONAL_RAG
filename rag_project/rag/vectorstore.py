import os
import faiss
import pickle
import numpy as np
from config import config

def create_faiss_index(embeddings):
    """Creates a FAISS index from numerical embeddings."""
    dimension = len(embeddings[0])
    index = faiss.IndexFlatL2(dimension)
    index.add(np.array(embeddings).astype('float32'))
    return index

def save_faiss(index, chunks):
    """Saves the FAISS index and text chunks to disk."""
    if not os.path.exists(config.VECTOR_STORE_PATH):
        os.makedirs(config.VECTOR_STORE_PATH)
    
    faiss.write_index(index, os.path.join(config.VECTOR_STORE_PATH, "index.faiss"))
    with open(os.path.join(config.VECTOR_STORE_PATH, "chunks.pkl"), "wb") as f:
        pickle.dump(chunks, f)

def safe_load_faiss():
    """Loads the FAISS index and chunks from disk safely."""
    index_path = os.path.join(config.VECTOR_STORE_PATH, "index.faiss")
    chunks_path = os.path.join(config.VECTOR_STORE_PATH, "chunks.pkl")

    if not os.path.exists(index_path) or not os.path.exists(chunks_path):
        raise FileNotFoundError("FAISS index files not found.")

    index = faiss.read_index(index_path)
    with open(chunks_path, "rb") as f:
        chunks = pickle.load(f)
    return index, chunks

def search_faiss(query_vector, top_k=3):
    """Performs a similarity search in the FAISS index."""
    index, chunks = safe_load_faiss()
    query_vector = np.array([query_vector]).astype('float32')
    distances, indices = index.search(query_vector, top_k)
    return [chunks[i] for i in indices[0] if i != -1]

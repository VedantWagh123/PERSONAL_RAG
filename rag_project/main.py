import sys
import os

# Add current directory to path for clean imports
sys.path.append(os.path.dirname(__file__))

from rag.loader import load_documents
from rag.chunker import split_text_into_chunks
from rag.embedder import embed_chunks
from rag.vectorstore import create_faiss_index, save_faiss
from config import config

def main():
    """Main pipeline for ingestion and indexing."""
    try:
        print("--- RAG Project: Indexing Pipeline ---")
        
        # 1. Load Documents
        print(f"Loading files from {config.DATA_DIR}...")
        text = load_documents(config.DATA_DIR)
        
        # 2. Chunking
        print("Splitting text into chunks...")
        chunks = split_text_into_chunks(text)
        print(f"Total chunks created: {len(chunks)}")
        
        # 3. Embedding
        print("Generating embeddings (using local model)...")
        embeddings = embed_chunks(chunks)
        
        # 4. Vector Store
        print("Creating and saving FAISS index...")
        index = create_faiss_index(embeddings)
        save_faiss(index, chunks)
        
        print("\nSUCCESS: Knowledge base is ready!")
        
    except Exception as e:
        print(f"FATAL ERROR: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()

from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv("GOOGLE_API_KEY")
print("API KEY LOADED:", API_KEY[:5] if API_KEY else "NOT FOUND")

if not API_KEY:
    raise ValueError("GOOGLE_API_KEY missing. Check .env file")

class Config:
    """Central configuration for the RAG project."""
    
    # API Keys
    GEMINI_API_KEY = API_KEY
    
    # Settings
    TOP_K = 3
    CHUNK_SIZE = 500
    CHUNK_OVERLAP = 50
    
    # Paths
    VECTOR_STORE_PATH = "vectorstore/faiss_index"
    DATA_DIR = "data"
    
    # Models
    EMBEDDING_MODEL = "all-MiniLM-L6-v2"

config = Config()

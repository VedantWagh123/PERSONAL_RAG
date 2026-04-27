from typing import List
from langchain_text_splitters import RecursiveCharacterTextSplitter
from config import config

def split_text_into_chunks(text: str) -> List[str]:
    """Splits the combined text into chunks using a tokenizer-aware splitter."""
    if not text or not text.strip():
        raise ValueError("Text to split is empty.")

    splitter = RecursiveCharacterTextSplitter.from_tiktoken_encoder(
        model_name="gpt-4",
        chunk_size=config.CHUNK_SIZE,
        chunk_overlap=config.CHUNK_OVERLAP,
        separators=["\n\n", "\n", " ", ""]
    )

    raw_chunks = splitter.split_text(text)
    chunks = [chunk.strip() for chunk in raw_chunks if chunk and chunk.strip()]

    if not chunks:
        raise ValueError("Chunking resulted in 0 valid chunks.")
    return chunks

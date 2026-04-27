import os
from pypdf import PdfReader
from config import config

def load_pdf(file_path: str) -> str:
    """Extracts text from a PDF file safely."""
    try:
        reader = PdfReader(file_path)
        text = ""
        for i, page in enumerate(reader.pages):
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
        return text
    except Exception as e:
        raise RuntimeError(f"Error loading PDF file {file_path}: {str(e)}")

def load_txt(file_path: str) -> str:
    """Reads a plain text file with UTF-8 encoding."""
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        raise RuntimeError(f"Error loading TXT file {file_path}: {str(e)}")

def validate_data_dir(data_dir: str):
    """Validates that the data directory exists and is not empty."""
    if not os.path.exists(data_dir):
        raise FileNotFoundError(f"Data directory '{data_dir}' does not exist.")
    if not os.path.isdir(data_dir):
        raise NotADirectoryError(f"Path '{data_dir}' is not a directory.")
    if not os.listdir(data_dir):
        raise ValueError(f"Data directory '{data_dir}' is empty.")

def load_documents(data_dir: str) -> str:
    """Scans the data directory, loads supported files, and returns combined text."""
    validate_data_dir(data_dir)
    combined_text = ""
    files_processed = 0
    for filename in os.listdir(data_dir):
        file_path = os.path.join(data_dir, filename)
        if os.path.isdir(file_path): continue
        
        try:
            if filename.lower().endswith(".pdf"):
                combined_text += load_pdf(file_path) + "\n"
                files_processed += 1
            elif filename.lower().endswith(".txt"):
                combined_text += load_txt(file_path) + "\n"
                files_processed += 1
        except Exception as e:
            print(f"Error processing {filename}: {e}")
            
    if files_processed == 0:
        raise ValueError(f"No valid files found in '{data_dir}'.")
    return combined_text

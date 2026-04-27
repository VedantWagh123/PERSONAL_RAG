import google.generativeai as genai
from dotenv import load_dotenv
import os
from config import config

load_dotenv()

API_KEY = os.getenv("GOOGLE_API_KEY")
print("API KEY LOADED:", API_KEY[:5] if API_KEY else "NOT FOUND")

if not API_KEY:
    raise ValueError("GOOGLE_API_KEY missing. Check .env file")

# Configure API
genai.configure(api_key=API_KEY)

# Global cache for the working model
_CACHED_MODEL = None

def get_working_model():
    """Dynamically detects and returns a working Gemini model with caching."""
    global _CACHED_MODEL
    
    if _CACHED_MODEL:
        return _CACHED_MODEL

    try:
        # Prioritized models for stability
        preferred_models = ["gemini-1.5-flash", "gemini-1.5-pro", "gemini-1.0-pro"]
        
        available_models = [m.name for m in genai.list_models() if "generateContent" in m.supported_generation_methods]
        
        # 1. Try preferred models first (stripping 'models/' prefix if necessary)
        for pref in preferred_models:
            for avail in available_models:
                if pref in avail:
                    try:
                        print(f"[INFO] Using preferred model: {avail}")
                        _CACHED_MODEL = genai.GenerativeModel(avail)
                        return _CACHED_MODEL
                    except Exception:
                        continue

        # 2. Fallback to any available model
        if available_models:
            selected = available_models[0]
            print(f"[INFO] Falling back to available model: {selected}")
            _CACHED_MODEL = genai.GenerativeModel(selected)
            return _CACHED_MODEL

        raise Exception("No working Gemini model found in your account")

    except Exception as e:
        # If list_models fails, try a direct fallback to gemini-1.5-flash
        try:
            print("[WARNING] Model listing failed, attempting direct fallback to gemini-1.5-flash")
            _CACHED_MODEL = genai.GenerativeModel("gemini-1.5-flash")
            return _CACHED_MODEL
        except:
            raise RuntimeError(f"Gemini model detection failed. Ensure your API key is valid and has access to Gemini models. Error: {e}")

def safe_generate(prompt: str) -> str:
    """Generates a response using the detected Gemini model with robust error handling."""
    try:
        model = get_working_model()
        response = model.generate_content(prompt)
        
        if not response or not hasattr(response, 'text'):
            return "Error: Gemini returned an empty or invalid response."
            
        return response.text
    except Exception as e:
        error_msg = str(e)
        print(f"[ERROR] LLM Generation Failed: {error_msg}")
        
        if "404" in error_msg:
            return "Error: Gemini Model not found (404). Please check if your API key has access to the selected model."
        if "429" in error_msg:
            return "Error: Quota exceeded (429). Please wait a moment before trying again."
        if "401" in error_msg or "403" in error_msg:
            return "Error: Authentication failed. Please check your GOOGLE_API_KEY in the .env file."
            
        return f"Error generating response: {error_msg}"

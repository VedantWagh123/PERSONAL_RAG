import google.generativeai as genai
import os
from config import config

# Configure API
genai.configure(api_key=config.GEMINI_API_KEY)

def get_working_model():
    """Dynamically detects and returns a working Gemini model."""
    try:
        models = genai.list_models()

        for m in models:
            if "generateContent" in m.supported_generation_methods:
                try:
                    # Filter out older or deprecated models if necessary
                    # but following the prompt to use dynamic detection.
                    print(f"[INFO] Dynamically selected model: {m.name}")
                    return genai.GenerativeModel(m.name)
                except:
                    continue

        raise Exception("No working Gemini model found")

    except Exception as e:
        raise RuntimeError(f"Model detection failed: {e}")

def safe_generate(prompt: str) -> str:
    """Generates a response using the dynamically detected Gemini model."""
    try:
        model = get_working_model()
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        print(f"[ERROR] LLM Generation Failed: {e}")
        return f"Error generating response: {str(e)}"

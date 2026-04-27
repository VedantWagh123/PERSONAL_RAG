import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")
print(f"Key found: {api_key}")

genai.configure(api_key=api_key)

try:
    for m in genai.list_models():
        print(m.name)
    print("Success")
except Exception as e:
    print(f"Failed: {e}")

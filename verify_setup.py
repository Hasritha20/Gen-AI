"""
verify_setup.py
Run this after setting your .env file.
It will test OpenAI and Google Gemini connections.
"""

import os
from dotenv import load_dotenv

# Load keys from .env
load_dotenv()
openai_key = os.getenv("OPENAI_API_KEY")
google_key = os.getenv("GOOGLE_API_KEY")

# ---- Test OpenAI ----
def test_openai():
    try:
        from openai import OpenAI
        client = OpenAI(api_key=openai_key)
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": "Say hello"}],
            max_tokens=10
        )
        print("[OpenAI] SUCCESS:", response.choices[0].message.content)
    except Exception as e:
        print("[OpenAI] FAILURE:", e)

# ---- Test Google Gemini ----
def test_google():
    try:
        import google.generativeai as genai
        genai.configure(api_key=google_key)
        model = genai.GenerativeModel("gemini-1.5-flash")
        response = model.generate_content("Say hello")
        print("[Google Gemini] SUCCESS:", response.text)
    except Exception as e:
        print("[Google Gemini] FAILURE:", e)

if __name__ == "__main__":
    test_openai()
    test_google()

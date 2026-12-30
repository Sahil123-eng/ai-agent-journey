from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found")

client = genai.Client(api_key=api_key)

try:
    response = client.interactions.create(
        model="gemini-3.8-flash",
        input="Explain what an AI agent is in simple words."
    )

    print("Gemini Response:")
    print(response.output_text)

except Exception as e:
    print("Gemini API Error:", str(e))
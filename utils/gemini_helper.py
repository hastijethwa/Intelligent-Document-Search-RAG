import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai

# Load .env from project root
load_dotenv(dotenv_path=Path(__file__).resolve().parent.parent / ".env")

api_key = os.getenv("GOOGLE_API_KEY")

print("API KEY LOADED:", "Yes" if api_key else "No")

# Create client
client = genai.Client(api_key=api_key)


def generate_answer(question, context):
    prompt = f"""
You are an AI assistant.

Answer ONLY using the provided context.

If the answer is not present in the context, reply:
"I couldn't find that information in the uploaded documents."

Context:
{context}

Question:
{question}

Answer:
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )

    return response.text
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()


def generate_answer(question, sources):
    context = "\n\n".join(
        f"(Page {source['page']}) {source['text']}" for source in sources
    )

    prompt = f"""
Answer the question using ONLY the provided context.
If the answer is not in the context, say you cannot find it in the provided document.

Context:
{context}

Question:
{question}
"""

    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text

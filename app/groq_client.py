
from groq import Groq
from app.config import GROQ_API_KEY

class GroqClient:
    def __init__(self):
        self.client = Groq(api_key=GROQ_API_KEY)
        self.model = "groq/compound-mini"  # small, supported

    def generate(self, context, question):
        prompt = f"""
You are a legal document analyst.

Use ONLY the context below.
If answer not present, say:
"I cannot find this in the documents."

Context:
{context}

Question:
{question}

Answer:
"""
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}]
        )

        return response.choices[0].message.content

import os

try:
    from openai import OpenAI
except ImportError:
    OpenAI = None


class LLMClient:
    """
    Swappable LLM interface.

    If an OpenAI API key is available, use a real model.
    Otherwise, fall back to a simple grounded response.
    """

    def __init__(self):
        self.client = None

        api_key = os.getenv("OPENAI_API_KEY")

        if OpenAI and api_key:
            self.client = OpenAI(api_key=api_key)

    def generate(self, question, context):

        if not context:
            return "I couldn't find evidence in the supplied documents."

        # ---------- Fallback ----------
        if self.client is None:

            return (
                "No LLM API configured.\n\n"
                "Relevant Context:\n\n"
                f"{context}"
            )

        prompt = f"""
You are an engineering document assistant.

Use ONLY the supplied context.

If the answer is not available, say:

"I couldn't find evidence in the supplied documents."

Context:

{context}

Question:

{question}
"""

        response = self.client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response.choices[0].message.content
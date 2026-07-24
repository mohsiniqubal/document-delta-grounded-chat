import os
from dotenv import load_dotenv

load_dotenv()

# -------------------------------
# OpenAI
# -------------------------------
try:
    from openai import OpenAI
except ImportError:
    OpenAI = None

# -------------------------------
# Gemini
# -------------------------------
try:
    from google import genai
except ImportError:
    genai = None


class LLMClient:

    def __init__(self):

        self.provider = None
        self.client = None

        provider = os.getenv("LLM_PROVIDER", "").strip().lower()

        # -------------------------------
        # OpenAI
        # -------------------------------

        if provider == "openai":

            api_key = os.getenv("OPENAI_API_KEY")

            if OpenAI and api_key:
                self.provider = "openai"
                self.client = OpenAI(api_key=api_key)
                return

        # -------------------------------
        # Gemini
        # -------------------------------

        if provider == "gemini":

            api_key = os.getenv("GEMINI_API_KEY")

            if genai and api_key:
                self.provider = "gemini"
                self.client = genai.Client(api_key=api_key)
                return

    # --------------------------------------------------

    def build_prompt(self, question, context):

        return f"""
You are an AI assistant for engineering drawing comparison.

The supplied context comes from:
- Engineering drawing revisions
- Delta report
- Added items
- Modified items
- Removed items

Instructions:

1. Answer ONLY using the supplied context.
2. If the user asks about changes, summarize the ADDED, MODIFIED and REMOVED items.
3. Use bullet points.
4. Mention page numbers whenever possible.
5. Do NOT invent information.
6. Only reply "I couldn't find evidence in the supplied documents." if the context is completely empty or unrelated.

Context
--------
{context}

Question
--------
{question}

Answer
--------
"""

    # --------------------------------------------------

    def generate(self, question, context):

        if not context.strip():
            return "I couldn't find evidence in the supplied documents."

        prompt = self.build_prompt(question, context)

        # -------------------------------
        # OpenAI
        # -------------------------------

        if self.provider == "openai":

            try:

                response = self.client.chat.completions.create(
                    model="gpt-4.1-mini",
                    temperature=0,
                    messages=[
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ]
                )

                return response.choices[0].message.content.strip()

            except Exception as e:
                return f"OpenAI Error:\n\n{e}"

        # -------------------------------
        # Gemini
        # -------------------------------

        if self.provider == "gemini":

            try:

                response = self.client.models.generate_content(
                    model="gemini-3-flash-preview",
                    contents=prompt
                )

                if hasattr(response, "text") and response.text:
                    return response.text.strip()

                return "Gemini returned an empty response."

            except Exception as e:
                return f"Gemini Error:\n\n{e}"

        return (
            "⚠️ No LLM provider configured.\n\n"
            "Please configure your .env file:\n\n"
            "LLM_PROVIDER=gemini\n"
            "GEMINI_API_KEY=YOUR_API_KEY"
        )
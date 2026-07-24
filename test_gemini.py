from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

MODEL = "gemini-3-flash-preview"

try:
    response = client.models.generate_content(
        model=MODEL,
        contents="Reply only with: Gemini is working!"
    )

    print("SUCCESS!")
    print(response.text)

except Exception as e:
    print(e)
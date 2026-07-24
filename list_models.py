from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

print(f"{'MODEL':70} | METHODS")
print("-" * 120)

for model in client.models.list(config={"page_size": 100}):
    methods = []

    if hasattr(model, "supported_actions"):
        methods = model.supported_actions
    elif hasattr(model, "supported_generation_methods"):
        methods = model.supported_generation_methods

    print(f"{model.name:70} | {methods}")
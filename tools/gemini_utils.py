from google import genai
import os
import vertexai
from vertexai.generative_models import GenerativeModel

# vertexai.init(project="gen-lang-client-0475992733", location="us-central1",key_path="key.json")

API_KEY = os.getenv("GENAI_API_KEY")
client = genai.Client(vertexai=True,api_key=API_KEY)

def call_gemini(prompt: str, max_tokens: int = 500):
    model = GenerativeModel("gemini-2.5-flash") # Use Vertex version
    response = model.generate_content(prompt)
    return response.text

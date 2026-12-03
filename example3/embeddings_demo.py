import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
     base_url="https://openrouter.ai/api/v1",
)
texts = [
    "I forgot my password.",
    "How can I reset my password?",
    "I enjoy eating pizza."
]

response = client.embeddings.create(
    model="nvidia/nemotron-3.5-embed-1b:free",
    input=texts
)

for item in response.data:
    embedding = item.embedding

    print("Text index:", item.index)
    print("Dimensions:", len(embedding))
    print()
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
     base_url="https://openrouter.ai/api/v1",
)
text = "I am learning Python programming"

response = client.embeddings.create(
    model="nvidia/nemotron-3.5-embed-1b:free",
    input=text
)

embedding = response.data[0].embedding

print(embedding)
print("Total dimensions:", len(embedding))
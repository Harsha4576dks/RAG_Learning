import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(    
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)

question = input("Ask a question: ")

response = client.responses.create(
    model="nvidia/nemotron-3-ultra-550b-a55b:free",
    input=question
)

print("/n AI Answer:")
print(response.output_text)
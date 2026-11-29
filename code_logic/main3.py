import os 
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(    
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)

question = input("Ask a python question:")

response = client.responses.create(
        model="nvidia/nemotron-3-ultra-550b-a55b:free",
        instructions="You are a beginner-friendly Python teacher. Explain concepts in simple English. Give one short code example.",
        input=question
)

print(response.output_text)

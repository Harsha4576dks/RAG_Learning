import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(    
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)

question = input("Ask a question: ")


try:
    response = client.responses.create(
        model="nvidia/nemotron-3-ultra-550b-a55b:free",
        input=question
    )

    print("\nAI Answer:")
    print(response.output_text)

except Exception as e:
    print("Something went wrong:", e)
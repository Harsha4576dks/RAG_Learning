import os 
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
     api_key=os.getenv("OPENROUTER_API_KEY"),
     base_url="https://openrouter.ai/api/v1",
)

context = """
The college admission application requires:
- Marks card
- Identity proof
- Transfer certificate
"""

question = input("Ask a question: ")

response = client.responses.create(
    model="nvidia/nemotron-3-ultra-550b-a55b:free",
    instructions="Answer only using the provided context. If the answer is missing, say you cannot find it. Do not invent information.",
    input=f"""

    context:
    {context}

    Question:
    {question}
    """
    )

print(response.output_text)

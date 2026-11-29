import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
     api_key=os.getenv("OPENROUTER_API_KEY"),
     base_url="https://openrouter.ai/api/v1",
)

question = input("Ask a question based on python: ")


try:
    response = client.responses.create(
        model="nvidia/nemotron-3-ultra-550b-a55b:free",
        instructions="Answer only using the provided context." \
        " If the answer is missing, say you cannot find it." \
        " Do not invent information."\
        "Use instructions as a beginner-friendly tutor."\
        "Explain concepts using simple English."\
        "Include one code example."\
        "Include one practice question." \
        "Limit the answer to a reasonable length..",
        input=f"""
        
        question:
        {question}
        """
    )
    print("\n AI Answer:")
    print(response.output_text)

except Exception as e:
    print("something went wrong", e)
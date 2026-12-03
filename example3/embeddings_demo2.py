import math
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(    
     api_key=os.getenv("OPENROUTER_API_KEY"),
     base_url="https://openrouter.ai/api/v1",
     )

def cosine_similarity(vector_a, vector_b):

    dot_product = sum(
        a * b for a, b in zip(vector_a, vector_b)
    )

    magnitude_a = math.sqrt(
        sum(a * a for a in vector_a)
    )

    magnitude_b = math.sqrt(
        sum(b * b for b in vector_b)
    )

    if magnitude_a == 0 or magnitude_b == 0:
        return 0.0

    return dot_product / (magnitude_a * magnitude_b)

documents = [
    "Python inheritance allows one class to acquire methods from another class.",
    "Python lists are used to store multiple values.",
    "Python functions allow reusable blocks of code.",
    "Python classes are used to create objects."
]

# Generate document embeddings

document_response = client.embeddings.create(
    model="nvidia/nemotron-3.5-embed-1b:free",
    input=documents
)

document_embeddings = sorted(
    document_response.data,
    key=lambda item: item.index
)

# Get user question

question = input("Ask your question: ")

# Generate question embedding

query_response = client.embeddings.create(
    model="nvidia/nemotron-3.5-embed-1b:free",
    input=question
)

query_embedding = query_response.data[0].embedding

# Compare question with document embeddings

results = []

for index, item in enumerate(document_embeddings):

    score = cosine_similarity(
        query_embedding,
        item.embedding
    )

    results.append({
        "text": documents[index],
        "score": score
    })

# Sort results by similarity

results.sort(
    key=lambda item: item["score"],
    reverse=True
)

# Display results

print("\nMost relevant documents:\n")

for result in results:

    print("Document:", result["text"])
    print("Similarity:", round(result["score"], 4))
    print()
import chromadb
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

openai_client = OpenAI(
     api_key=os.getenv("OPENROUTER_API_KEY"),
     base_url="https://openrouter.ai/api/v1",
)

client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection  = client.get_or_create_collection(
    name="python_documents"
)


documents = [
    "Python inheritance allows one class to acquire methods from another class.",
    "Python lists store multiple values in a single variable.",
    "Python functions allow reusable blocks of code.",
    "Python classes are used to create objects."
]

response = openai_client.embeddings.create(
    model = "nvidia/nemotron-3.5-embed-1b:free",
    input = documents
)

embeddings = [
    item.embedding
    for item in sorted(response.data, key=lambda item: item.index)
]

collection.upsert(
    ids=["doc1", "doc2", "doc3", "doc4"],
    documents=documents,
    embeddings=embeddings,
    metadatas=[
        {"topic": "inheritance", "page_number": 5},
        {"topic": "lists", "page_number": 10},
        {"topic": "functions", "page_number": 15},
        {"topic": "classes", "page_number": 20}
    ]
)

print("Documents stored successfully!")

question = input("\n Ask your question:")

query_response = openai_client.embeddings.create(
    model = "nvidia/nemotron-3.5-embed-1b:free",
    input=question
)

query_embedding = query_response.data[0].embedding

results = collection.query(
    query_embeddings=[query_embedding],
    n_results=2
)

print("\nRelevant documents:")

for document, metadata in zip(
    results["documents"][0],
    results["metadatas"][0]
):
    print("\nDocument:", document)
    print("Metadata:", metadata)

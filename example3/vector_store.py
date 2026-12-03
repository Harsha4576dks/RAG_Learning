import chromadb
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

openai_client = OpenAI()

client = chromadb.PersistentClient(
    path="./chroma_db"
)

print("chromaDB connected successfully")

collection  = client.get_or_create_collection(
    name="python_documents"
)

print("Collection created successfully")

documents = [
    "Python inheritance allows one class to acquire methods from another class.",
    "Python lists store multiple values in a single variable.",
    "Python functions allow reusable blocks of code."
]

response = openai_client.embeddings.create(
    model = "text-embedding-3-small",
    input = documents
)

embeddings = [
    item.embedding
    for item in sorted(response.data, keys=lambda item: item.index)
]

collection.upsert(
    ids=["doc1", "doc2", "doc3"],
    documents=documents,
    embeddings=embeddings
)

print("Documents stored successfully!")

question = input("Ask your question:")

query_response = openai_client.embeddings.create(
    model = "text-embedding-3-small",
    input=question
)

query_embedding = query_response.data[0].embedding

results = collection.query(
    query_embeddings=[query_embedding],
    n_results=2
)

print(results["documents"])
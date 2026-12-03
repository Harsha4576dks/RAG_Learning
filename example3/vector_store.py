import chromadb

client = chromadb.PersistentClient(
    path="./chroma_db"
)

print("chromaDB connected successfully")

collection  = client.get_or_create_collection(
    name="python_documents"
)

print("Collection created successfully")
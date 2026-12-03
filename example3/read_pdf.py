from pypdf import PdfReader
from chunking1 import chunk_text

reader = PdfReader("sample.pdf")

all_chunks = []

for page_number, page in enumerate(reader.pages, start=1):
    text = page.extract_text() or ""
    chunks = chunk_text(text, chunk_size=100, overlap=20)

    for chunk in chunks:
        all_chunks.append({
            "text":chunk,
            "page_number":page_number
        })

print("Total chunks:", len(all_chunks))

for i, chunk in enumerate(all_chunks, start=1):
    print(f"\n chunk {i}")  
    print("page:", chunk["page_number"])
    print(chunk["text"])
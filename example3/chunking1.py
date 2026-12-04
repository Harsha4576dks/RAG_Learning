def chunk_text(text, chunk_size=100, overlap=20):
    words = text.split()
    chunks = []
    start = 0
    while start < len(words):
        end = start + chunk_size
        chunk = words[start:end]
        chunks.append(" ".join(chunk))
        start = end - overlap
    return chunks


text = """
Python is a programming language.
Python supports functions.
Functions allow reusable code.
Python supports classes.
Classes allow object-oriented programming.
"""

chunks = chunk_text(text, chunk_size=10, overlap=3)

for i, chunk in enumerate(chunks, start=1):
    print(f"\nChunk {i}:")
    print(chunk)
from chunking import create_chunks

pages = [
    {
        "page_number": 1,
        "text": """
        Python is a programming language.

        Python supports object-oriented programming.

        A class is a blueprint for creating objects.

        Inheritance allows one class to reuse another class's properties and methods.
        """
    }
]

chunks = create_chunks(pages)

for index, chunk in enumerate(chunks):

    print("\nChunk:", index + 1)

    print("Page:", chunk["page_number"])

    print("Text:", chunk["text"])

    print("Length:", len(chunk["text"]))
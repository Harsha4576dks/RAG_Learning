def create_chunks(pages):

    chunks = []
    chunk_size = 500
    overlap = 100

    for page in pages:
        text = page["text"]
        paragraphs = [
            paragraph.strip()
            for paragraph in text.split("\n\n")
            if paragraph.strip()
        ]

        current_chunk = ""

        for paragraph in paragraphs:

            if len(paragraph) > chunk_size:
                chunks.append({
                    "text": current_chunk,
                    "page_number": page["page_number"]
                })
                current_chunk = ""

            start = 0

            while start < len(paragraph):
                end = start + chunk_size
                piece = paragraph[start:end].strip()

                if piece:
                    chunks.append({
                        "text": piece,
                        "page_number": page["page_number"]
                    })

                start += chunk_size - overlap

            continue

        if len(current_chunk)  + len(paragraph) <= chunk_size:

            if current_chunk:
                current_chunk += "\n\n" + paragraph
            else:
                current_chunk = paragraph

        else:

            if current_chunk:
                chunks.append({
                    "text": current_chunk,
                    "page_number": page["page_number"]
                })
            current_chunk = paragraph


        if current_chunk:
            chunks.append({
                "text": current_chunk,
                "page_number": page["page_number"]
            })

    return chunks
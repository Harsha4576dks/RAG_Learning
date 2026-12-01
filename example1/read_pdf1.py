from pypdf import PdfReader

try:
    reader = PdfReader("sample.pdf")

    if reader.is_encrypted:
        print("This PDF is encrypted")
    else:
        print("Total Pages:", len(reader.pages))

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""

        print(f"\n--- Page {page_number} ---")
        print(text)

except FileNotFoundError:
    print("PDF file not found.")

except Exception as e:
    print("Could not read PDF:", e)
from pypdf import PdfReader

reader = PdfReader("sample.pdf")

print("Total Pages:", len(reader.pages))

for page in reader.pages:
    text = page.extract_text()
    print(text)

    
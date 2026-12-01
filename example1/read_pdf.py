from pypdf import PdfReader

reader = PdfReader("sample.pdf")

all_text = ""

for page in reader.pages:
    text = page.extract_text() or ""
    all_text += text + "\n"

with open("extracted_text.txt", "w", encoding="utf-8") as file:
    file.write(all_text)

print("Text extraction completed.")
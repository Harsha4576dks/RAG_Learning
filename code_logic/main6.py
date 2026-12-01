from pypdf import PdfReader

try:
    reader = PdfReader("")
    all_text = ""

    if reader.is_encrypted:
        print("error occured during the extraction")
    else:
        print("Total pages:", len(reader.pages))

        for page_number, page in enumerate(reader.pages, start=1):
            text = page.extract_text()  or ""

            print(f"\n --page {page_number}---")
            print(text)
            all_text += text +"\n"

        with open ("requirement.txt","w",encoding="utf-8") as file:
            file.write(all_text)

except Exception as e:
     print("error occurred", e)
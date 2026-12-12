from pypdf import PdfReader

pdf_path = "knowledge_base/neft_faq.pdf"

reader = PdfReader(pdf_path)

text = ""

for page in reader.pages:
    page_text = page.extract_text()
    if page_text:
        text += page_text + "\n"

print(text[:3000])
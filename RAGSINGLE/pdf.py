from pypdf import PdfReader
def pdf(pdf_path: str) -> str:
    reader = PdfReader(pdf_path)
    text = ""

    for i in reader.pages:
        x = i.extract_text()
        if x:
            text += x + "\n"

    return text

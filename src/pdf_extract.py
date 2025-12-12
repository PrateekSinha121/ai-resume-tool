import io
import pdfplumber

def extract_text_from_pdf_bytes(pdf_bytes):
    text = ""
    with pdfplumber.open(io.BytesIO(pdf_bytes)) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text

def extract_text_from_file(path):
    with open(path, "rb") as f:
        return extract_text_from_pdf_bytes(f.read())

from pypdf import PdfReader
from docx import Document


def extract_pdf(file):
    documents = []

    reader = PdfReader(file)

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text()

        if text and text.strip():
            documents.append({
                "text": text,
                "source": file.name,
                "page": page_number
            })

    return documents


def extract_docx(file):
    documents = []

    doc = Document(file)

    text = "\n".join(
        paragraph.text
        for paragraph in doc.paragraphs
        if paragraph.text.strip()
    )

    if text.strip():
        documents.append({
            "text": text,
            "source": file.name,
            "page": None
        })

    return documents


def extract_text(file):
    if file.name.lower().endswith(".pdf"):
        return extract_pdf(file)

    elif file.name.lower().endswith(".docx"):
        return extract_docx(file)

    else:
        raise ValueError("Unsupported file type")
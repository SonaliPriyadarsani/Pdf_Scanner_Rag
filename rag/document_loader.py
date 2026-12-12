from pypdf import PdfReader


def load_pdf(pdf_path):

    reader = PdfReader(pdf_path)

    documents = []

    for page_number, page in enumerate(reader.pages):

        text = page.extract_text()

        documents.append({
            "page": page_number + 1,
            "text": text
        })

    return documents
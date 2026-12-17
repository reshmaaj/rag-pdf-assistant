import pdfplumber


def extract_pages(pdf_path):
    pages = []

    with pdfplumber.open(pdf_path) as pdf:
        for number, page in enumerate(pdf.pages, start=1):
            text = page.extract_text()

            if text:
                pages.append({"page": number, "text": text})

    return pages

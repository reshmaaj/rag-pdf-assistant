import sys

from rag.pdf_loader import extract_pages

pdf_path = sys.argv[1] if len(sys.argv) > 1 else "data/FinalReport.pdf"
pages = extract_pages(pdf_path)

print("Pages with text:", len(pages))
if pages:
    print(pages[0]["text"][:1000])

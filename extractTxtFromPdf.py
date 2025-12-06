import fitz  # PyMuPDF

# Open a PDF file
doc = fitz.open("example.pdf")

# Iterate over pages and extract text
for page_num, page in enumerate(doc, start=1):
    text = page.get_text()
    print(f"--- Page {page_num} ---")
    print(text)

doc.close()

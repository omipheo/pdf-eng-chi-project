import fitz

doc = fitz.open("example.pdf")

for page_num, page in enumerate(doc, start=1):
    results = page.search_for("candle")

    for rect in results:
        page.add_highlight_annot(rect)

doc.save("highlighted.pdf")
doc.close()

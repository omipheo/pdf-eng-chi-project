import fitz

doc = fitz.open()

# Add a blank page
page = doc.new_page()

# Draw text
page.insert_text((72, 72), "Hello PyMuPDF!", fontsize=24, color=(0, 0, 1))

doc.save("output.pdf")
doc.close()

import fitz
import os

doc = fitz.open("example.pdf")
os.makedirs("images", exist_ok=True)

for page_index, page in enumerate(doc):
    image_list = page.get_images(full=True)

    for img_index, img in enumerate(image_list, start=1):
        xref = img[0]
        pix = fitz.Pixmap(doc, xref)

        if pix.alpha:  
            pix = fitz.Pixmap(fitz.csRGB, pix)

        image_path = f"images/page{page_index+1}_img{img_index}.png"
        pix.save(image_path)
        print("Saved:", image_path)

doc.close()

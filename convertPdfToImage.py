import fitz  # PyMuPDF
import os

def pdf_to_images(pdf_path, output_folder="images", dpi=150):
    # Create folder if not exists
    os.makedirs(output_folder, exist_ok=True)

    # Open PDF
    doc = fitz.open(pdf_path)

    for page_number in range(len(doc)):
        page = doc[page_number]
        pix = page.get_pixmap(dpi=dpi)

        # Output filename
        image_path = os.path.join(output_folder, f"page_{page_number+1}.png")

        # Save image
        pix.save(image_path)
        print(f"Saved: {image_path}")

    doc.close()
    print("Done!")

# Example usage
pdf_to_images("example.pdf")

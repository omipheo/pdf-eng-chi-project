import fitz
from langdetect import detect
from googletrans import Translator
import os

translator = Translator()


def extract_pdf_content(pdf_path, output_img_dir="images"):
    os.makedirs(output_img_dir, exist_ok=True)
    doc = fitz.open(pdf_path)

    pages_data = []

    for page_index, page in enumerate(doc):
        text_blocks = []
        image_blocks = []

        # Extract text using blocks
        blocks = page.get_text("blocks")
        for block in blocks:
            x0, y0, x1, y1, text, block_no, block_type = block
            if block_type == 0 and text.strip():
                text_blocks.append((x0, y0, x1, y1, text.strip()))

        # Extract images
        images = page.get_images(full=True)
        for img_index, img in enumerate(images):
            xref = img[0]
            try:
                img_rects = page.get_image_rects(xref)
                if img_rects:
                    rect = img_rects[0]
                    x0, y0, x1, y1 = rect
                else:
                    x0, y0, x1, y1 = 50, 50, 300, 300

                pix = fitz.Pixmap(doc, xref)
                if pix.alpha:
                    pix = fitz.Pixmap(fitz.csRGB, pix)

                img_path = f"{output_img_dir}/p{page_index+1}_img{img_index}.png"
                pix.save(img_path)
                pix = None

                image_blocks.append((x0, y0, x1, y1, img_path))
            except Exception as e:
                print(f"  ✗ Image extraction error: {e}")

        pages_data.append({
            "text_blocks": text_blocks,
            "image_blocks": image_blocks,
            "page_size": (page.rect.width, page.rect.height)
        })

    doc.close()
    return pages_data


def translate_text_blocks(text_blocks, target_lang="zh-cn"):
    translated = []

    for x0, y0, x1, y1, text in text_blocks:
        try:
            lang = detect(text)
            if lang != "zh-cn":
                translated_text = translator.translate(text, dest=target_lang).text
            else:
                translated_text = text
        except Exception as e:
            translated_text = text

        translated.append((x0, y0, x1, y1, translated_text))

    return translated


def build_translated_pdf(pages_data, output_pdf="output_translated.pdf", font_file=None):
    doc = fitz.open()
    
    # Load the font
    chinese_font = None
    if font_file and os.path.exists(font_file):
        print(f"Loading font: {font_file}")
        try:
            chinese_font = fitz.Font(fontfile=font_file)
            print(f"✓ Font loaded successfully")
        except Exception as e:
            print(f"✗ Font loading failed: {e}")
            chinese_font = None

    for page_idx, page in enumerate(pages_data):
        width, height = page["page_size"]
        new_page = doc.new_page(width=width, height=height)
        
        print(f"\nPage {page_idx + 1}:")

        # Insert images first
        for x0, y0, x1, y1, img_path in page["image_blocks"]:
            try:
                rect = fitz.Rect(x0, y0, x1, y1)
                new_page.insert_image(rect, filename=img_path)
                print(f"  ✓ Image inserted")
            except Exception as e:
                print(f"  ✗ Image error: {e}")

        # Insert translated text using TextWriter (most reliable for Chinese)
        text_count = 0
        for x0, y0, x1, y1, text in page["translated_text"]:
            if not text.strip():
                continue
                
            try:
                if chinese_font:
                    # Use TextWriter with custom font
                    tw = fitz.TextWriter(new_page.rect)
                    tw.append(
                        (x0, y0 + 10),
                        text,
                        font=chinese_font,
                        fontsize=8,
                    )
                    tw.write_text(new_page)
                    text_count += 1
                else:
                    # Fallback to insert_textbox with built-in CJK font
                    box_width = x1 - x0
                    expanded_x1 = min(x1 + box_width * 1.5, width - 10)
                    rect = fitz.Rect(x0, y0, expanded_x1, y1)
                    
                    rc = new_page.insert_textbox(
                        rect,
                        text,
                        fontsize=8,
                        fontname="cjk",
                        align=fitz.TEXT_ALIGN_LEFT,
                    )
                    
                    if rc >= 0:
                        text_count += 1
                    else:
                        # Final fallback
                        new_page.insert_text(
                            (x0, y0 + 10),
                            text,
                            fontsize=8,
                            fontname="cjk",
                        )
                        text_count += 1
                    
            except Exception as e:
                print(f"  ✗ Text error: {e}")

        print(f"  ✓ Inserted {text_count}/{len(page['translated_text'])} text blocks")

    page_count = doc.page_count
    doc.save(output_pdf)
    doc.close()
    print(f"\n✓ PDF saved: {output_pdf} ({page_count} pages)")


def translate_pdf_to_chinese(input_pdf, output_pdf="translated.pdf", font_file=None):
    print(f"{'='*60}")
    print(f"Processing: {input_pdf}")
    print(f"{'='*60}")
    
    if font_file:
        if os.path.exists(font_file):
            print(f"✓ Font file found: {font_file}")
        else:
            print(f"✗ Font file NOT found: {font_file}")
            font_file = None
    
    pages = extract_pdf_content(input_pdf)
    
    print(f"\n{'='*60}")
    print(f"Translating {len(pages)} page(s)...")
    print(f"{'='*60}")

    for p in pages:
        p["translated_text"] = translate_text_blocks(p["text_blocks"])

    print(f"\n{'='*60}")
    print("Building PDF...")
    print(f"{'='*60}")
    
    build_translated_pdf(pages, output_pdf, font_file)

    print(f"\n✓ Done! Output: {output_pdf}")


if __name__ == "__main__":
    translate_pdf_to_chinese("example.pdf", "example_chinese.pdf", font_file="SimSun.ttf")
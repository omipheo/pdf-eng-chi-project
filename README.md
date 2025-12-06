# PyMuPDF Demo Project

A comprehensive collection of Python scripts demonstrating various PDF manipulation capabilities using PyMuPDF (fitz library).

## 📋 Project Overview

This project showcases different operations you can perform on PDF files using PyMuPDF, including text extraction, image extraction, PDF creation, conversion, translation, and searching.

## 🛠️ Installation

### Prerequisites
- Python 3.10 or higher
- Virtual environment (included in this project as `pymupdfVenv`)

### Setup

1. **Activate the virtual environment:**

   **Windows:**
   ```bash
   pymupdfVenv\Scripts\activate
   ```

   **Linux/Mac:**
   ```bash
   source pymupdfVenv/bin/activate
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## 📁 File Descriptions

### Python Scripts

#### 1. **convertPdfToImage.py**
Converts PDF pages into individual image files (PNG format).

**Features:**
- Converts each page of a PDF to a separate image
- Customizable DPI (default: 150)
- Automatically creates output folder
- Saves images with sequential naming (page_1.png, page_2.png, etc.)

**Usage:**
```python
pdf_to_images("example.pdf", output_folder="images", dpi=150)
```

---

#### 2. **createNewPdfAndDrawTxt.py**
Creates a new PDF document from scratch and draws text on it.

**Features:**
- Creates a blank PDF document
- Adds new pages
- Inserts text with custom font size and color
- Demonstrates basic PDF creation

**Usage:**
```python
python createNewPdfAndDrawTxt.py
```
Output: `output.pdf`

---

#### 3. **extractImgFromPdf.py**
Extracts all embedded images from a PDF document.

**Features:**
- Extracts all images from each page
- Handles images with alpha channels (transparency)
- Saves images as PNG files
- Organized output with page and image numbering

**Usage:**
```python
python extractImgFromPdf.py
```
Output: `images/page1_img1.png`, `images/page2_img1.png`, etc.

---

#### 4. **extractTxtFromPdf.py**
Extracts text content from all pages of a PDF document.

**Features:**
- Iterates through all pages
- Extracts plain text from each page
- Displays text with page numbers
- Simple and straightforward text extraction

**Usage:**
```python
python extractTxtFromPdf.py
```

---

#### 5. **extractTxtImageLayoutBlocks.py** ⭐ (Most Advanced)
The most comprehensive script that extracts text and images while preserving layout, translates content, and creates a new PDF.

**Features:**
- **Layout Preservation:** Extracts text blocks with position coordinates (x0, y0, x1, y1)
- **Image Extraction:** Extracts images with their positions in the layout
- **Language Detection:** Automatically detects text language using `langdetect`
- **Translation:** Translates text to Chinese (or any target language) using Google Translate
- **PDF Reconstruction:** Creates a new PDF with translated text and original images
- **Chinese Font Support:** Supports custom Chinese fonts (SimSun.ttf)
- **Smart Text Rendering:** Uses TextWriter for better Chinese character support

**Key Functions:**
- `extract_pdf_content()` - Extracts text and image blocks with positions
- `translate_text_blocks()` - Translates text blocks to target language
- `build_translated_pdf()` - Reconstructs PDF with translations
- `translate_pdf_to_chinese()` - Main function orchestrating the entire process

**Usage:**
```python
translate_pdf_to_chinese("example.pdf", "example_chinese.pdf", font_file="SimSun.ttf")
```

---

#### 6. **searchForTxtInPdf.py**
Searches for specific text in a PDF and highlights all occurrences.

**Features:**
- Searches for text across all pages
- Highlights found text with annotations
- Creates a new PDF with highlights
- Useful for document review and analysis

**Usage:**
```python
python searchForTxtInPdf.py
```
Output: `highlighted.pdf` (with "candle" highlighted)

---

### Configuration Files

#### **requirements.txt**
Lists all Python package dependencies required for this project.

**Key Dependencies:**
- `PyMuPDF` (fitz) - Core PDF manipulation library
- `googletrans==4.0.0rc1` - For text translation
- `langdetect==1.0.9` - For automatic language detection
- `httpx`, `httpcore`, `h11`, `h2` - HTTP client libraries for translation API
- `certifi`, `idna`, `rfc3986` - Supporting libraries for secure connections

---

### Font Files

#### **SimSun.ttf**
Chinese font file (SimSun) used for rendering Chinese characters in PDFs.

**Purpose:**
- Ensures proper Chinese character rendering in translated PDFs
- Used by `extractTxtImageLayoutBlocks.py` for Chinese text output
- Provides better character display than built-in CJK fonts

---

### Virtual Environment

#### **pymupdfVenv/**
Python virtual environment containing all installed packages and dependencies.

**Contents:**
- `Scripts/` - Python executables and activation scripts
- `Lib/site-packages/` - Installed Python packages
- `pyvenv.cfg` - Virtual environment configuration

---

## 🚀 Quick Start Examples

### Example 1: Extract Text from PDF
```python
python extractTxtFromPdf.py
```

### Example 2: Convert PDF to Images
```python
from convertPdfToImage import pdf_to_images
pdf_to_images("example.pdf", output_folder="my_images", dpi=300)
```

### Example 3: Translate PDF to Chinese
```python
from extractTxtImageLayoutBlocks import translate_pdf_to_chinese
translate_pdf_to_chinese("example.pdf", "translated.pdf", font_file="SimSun.ttf")
```

### Example 4: Search and Highlight Text
```python
# Modify searchForTxtInPdf.py to search for your term
# Change line 6: results = page.search_for("your_search_term")
python searchForTxtInPdf.py
```

## 📝 Notes

- All scripts expect an `example.pdf` file in the project root (modify paths as needed)
- Output files are saved in the project directory or in an `images/` subdirectory
- Make sure to activate the virtual environment before running scripts
- The translation script requires internet connection for Google Translate API

## 🔧 Common Issues and Solutions

**Issue:** Import error for `fitz`
- **Solution:** Make sure PyMuPDF is installed: `pip install PyMuPDF`

**Issue:** Chinese characters not displaying correctly
- **Solution:** Ensure `SimSun.ttf` font file is in the project directory

**Issue:** Translation fails
- **Solution:** Check internet connection; Google Translate API might have rate limits

## 📚 Resources

- [PyMuPDF Documentation](https://pymupdf.readthedocs.io/)
- [PyMuPDF GitHub](https://github.com/pymupdf/PyMuPDF)
- [PyMuPDF Recipes](https://pymupdf.readthedocs.io/en/latest/recipes.html)

## 📄 License

This is a demonstration project for educational purposes.

## 👨‍💻 Author

Created as a learning resource for PyMuPDF PDF manipulation capabilities.


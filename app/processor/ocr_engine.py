import pymupdf 
import pytesseract
from PIL import Image
import io
import os

def extract_text_from_pdf(pdf_path):
    """
    Sovereign OCR Engine: Optimized for local compute on Dell Precision 7780.
    Ensures text is captured regardless of PDF 'flavor'.
    """
    text = ""
    try:
        doc = pymupdf.open(pdf_path)
        
        for page_num in range(len(doc)):
            page = doc.load_page(page_num)
            # 1. Attempt Direct Digital Extraction
            page_text = page.get_text().strip()
            
            # 2. Fallback to OCR if page seems empty (Scanned Image check)
            if not page_text or len(page_text) < 10:
                print(f"[!] Low text density on page {page_num+1}. Running Tesseract...")
                pix = page.get_pixmap(matrix=pymupdf.Matrix(2, 2))
                img = Image.open(io.BytesIO(pix.tobytes()))
                page_text = pytesseract.image_to_string(img)
            
            text += page_text + "\n"
        
        doc.close()
        
        # CRITICAL DEBUG: Print what we found so we can see it in Terminal 1
        print(f"--- [DEBUG] OCR EXTRACTED TEXT START ---")
        print(text[:500]) # Show first 500 chars
        print(f"--- [DEBUG] OCR EXTRACTED TEXT END ---")
        
        return text
    except Exception as e:
        print(f"[X] OCR Error on {pdf_path}: {e}")
        return ""
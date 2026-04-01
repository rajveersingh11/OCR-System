import easyocr
import io
import numpy as np
from PIL import Image
from pypdf import PdfReader

class OCREngine:
    def __init__(self, languages=['en']):
        self.reader = easyocr.Reader(languages)
        print(f"OCR initialized for languages: {languages}")

    def extract_text_from_pdf(self, pdf_path):
        results = []
        try:
            pdf = PdfReader(pdf_path)
            total_pages = len(pdf.pages)
            print(f"Total pages in PDF: {total_pages}")

            for i, page in enumerate(pdf.pages):
                page_number = i + 1
                page_text = []
                
                # Check for images on the page
                if len(page.images) == 0:
                    print(f"Page {page_number}: No images found, attempting direct text extraction.")
                    text = page.extract_text()
                    if text:
                        page_text.append(text)
                else:
                    print(f"Page {page_number}: Found {len(page.images)} images. Processing OCR...")
                    for img_obj in page.images:
                        img_bytes = img_obj.data
                        img = Image.open(io.BytesIO(img_bytes))
                        # Convert PIL image to numpy array for EasyOCR
                        img_np = np.array(img)
                        # Perform OCR
                        ocr_result = self.reader.readtext(img_np, detail=0)
                        page_text.append(" ".join(ocr_result))
                
                full_page_text = "\n".join(page_text)
                results.append((page_number, full_page_text))
                print(f"Page {page_number}: OCR completed.")
                
            return results
        except Exception as e:
            print(f"Error during OCR extraction: {e}")
            raise

import os
from ocr_engine import OCREngine
from database_engine import DatabaseEngine
from nlp_engine import NLPEngine

def main():
    # Configuration
    pdf_path = "dataset/input/dsa.pdf"
    
    if not os.path.exists(pdf_path):
        print(f"Error: Input PDF file not found at {pdf_path}")
        return

    # Initialize Engines
    ocr = OCREngine(languages=['en'])
    db = DatabaseEngine()
    nlp = NLPEngine()

    try:
        # Step 1: Connect to Database
        print("Connecting to database...")
        db.connect()

        # Step 2: Perform OCR
        print(f"Processing PDF (OCR): {pdf_path}...")
        ocr_results = ocr.extract_text_from_pdf(pdf_path)

        # Step 3: Perform NLP (Keyword Extraction)
        print("Processing Text (NLP)...")
        all_texts = [text for _, text in ocr_results]
        all_keywords = nlp.extract_keywords(all_texts, top_n=5)

        # Step 4: Save results to Database
        filename = os.path.basename(pdf_path)
        print(f"Saving {len(ocr_results)} pages with keywords to database...")
        for i, (page_num, text) in enumerate(ocr_results):
            keywords_str = ", ".join(all_keywords[i])
            db.save_ocr_result(filename, page_num, text, keywords_str)
            print(f"Page {page_num} saved. Keywords: {keywords_str}")
        
        print("Process completed successfully.")

    except Exception as e:
        print(f"An error occurred during the process: {e}")
    finally:
        db.close()
        print("Database connection closed.")

if __name__ == "__main__":
    main()

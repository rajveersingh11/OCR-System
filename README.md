# PDF OCR and NLP Extraction Pipeline

This project is a comprehensive pipeline for extracting text from PDF files using OCR (Optical Character Recognition), analyzing the text to extract key terms using NLP (Natural Language Processing), and storing the results in a MySQL database.

## Features

-   **Intelligent PDF Processing**: Automatically detects if a PDF page contains extractable text or requires OCR for embedded images.
-   **High-Accuracy OCR**: Utilizes [EasyOCR](https://github.com/JaidedAI/EasyOCR) for robust text extraction from images.
-   **NLP Analysis**: Extracts top keywords from the processed text using TF-IDF (Term Frequency-Inverse Document Frequency) analysis via `scikit-learn` and `NLTK`.
-   **Database Integration**: Automatically manages MySQL database and table creation, storing results including filename, page number, full text, and extracted keywords.

## Project Structure

-   `main.py`: The entry point that orchestrates the OCR, NLP, and Database engines.
-   `ocr_engine.py`: Handles PDF reading and OCR processing using `Pypdf` and `EasyOCR`.
-   `nlp_engine.py`: Performs text cleaning, tokenization, and keyword extraction.
-   `database_engine.py`: Manages connections to MySQL and handles data persistence.
-   `dataset/`:
    -   `input/`: Directory for input PDF files (e.g., `dsa.pdf`).
    -   `output/`: (Optional) Directory for any generated output files.

## Prerequisites

-   Python 3.8+
-   MySQL Server
-   [Tesseract OCR](https://github.com/tesseract-ocr/tesseract) (Optional, EasyOCR uses its own models but may require system dependencies for OpenCV).

## Installation

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/rajveersingh11/OCR-System.git
    cd ocr-nlp-pipeline
    ```

2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Set up environment variables**:
    Create a `.env` file in the root directory with your MySQL credentials:
    ```env
    DB_HOST=localhost
    DB_USER=your_username
    DB_PASSWORD=your_password
    DB_NAME=ocr_db
    ```

## Usage

1.  Place your PDF files in the `dataset/input/` directory.
2.  Update the `pdf_path` in `main.py` if necessary (defaults to `dataset/input/dsa.pdf`).
3.  Run the pipeline:
    ```bash
    python main.py
    ```

## How It Works

1.  **OCR Engine**: Reads the PDF page by page. If no direct text is found, it extracts images from the page and runs them through EasyOCR.
2.  **NLP Engine**: Cleans the extracted text (lowercasing, removing punctuation/stopwords) and uses TF-IDF to identify the 5 most significant keywords for each page.
3.  **Database Engine**: Connects to MySQL, ensures the database and `ocr_results` table exist, and inserts the processed data.

## License

[MIT License](LICENSE)

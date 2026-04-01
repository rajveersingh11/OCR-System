import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

class DatabaseEngine:
    def __init__(self):
        self.host = os.getenv("DB_HOST")
        self.user = os.getenv("DB_USER")
        self.password = os.getenv("DB_PASSWORD")
        self.database = os.getenv("DB_NAME")
        self.conn = None
        self.cursor = None

    def connect(self):
        try:
            # Connect to MySQL first without DB to create it if it doesn't exist
            self.conn = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password
            )
            self.cursor = self.conn.cursor()
            self.cursor.execute(f"CREATE DATABASE IF NOT EXISTS {self.database}")
            self.conn.database = self.database
            
            # Create table if not exists
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS ocr_results (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    filename VARCHAR(255),
                    page_number INT,
                    extracted_text TEXT,
                    keywords TEXT,
                    processed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            # Also check if keywords column already exists (in case table was previously created)
            self.cursor.execute("SHOW COLUMNS FROM ocr_results LIKE 'keywords'")
            if not self.cursor.fetchone():
                self.cursor.execute("ALTER TABLE ocr_results ADD COLUMN keywords TEXT AFTER extracted_text")
                print("Added 'keywords' column to ocr_results table.")
            
            self.conn.commit()
            print(f"Connected to database: {self.database}")
        except mysql.connector.Error as err:
            print(f"Error: {err}")
            raise

    def save_ocr_result(self, filename, page_number, text, keywords=""):
        try:
            query = "INSERT INTO ocr_results (filename, page_number, extracted_text, keywords) VALUES (%s, %s, %s, %s)"
            self.cursor.execute(query, (filename, page_number, text, keywords))
            self.conn.commit()
        except mysql.connector.Error as err:
            print(f"Error saving to database: {err}")

    def close(self):
        if self.cursor:
            self.cursor.close()
        if self.conn:
            self.conn.close()

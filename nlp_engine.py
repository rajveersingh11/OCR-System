import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer
import string

class NLPEngine:
    def __init__(self):
        # Ensure NLTK resources are available
        try:
            nltk.data.find('corpora/stopwords')
            nltk.data.find('tokenizers/punkt')
        except LookupError:
            print("Downloading NLTK resources...")
            nltk.download('stopwords')
            nltk.download('punkt')
            nltk.download('punkt_tab')
        
        self.stop_words = set(stopwords.words('english'))

    def clean_text(self, text):
        """Preprocesses the text: lowercases, removes punctuation and stopwords."""
        if not text:
            return ""
        
        # Tokenize and lowercase
        tokens = word_tokenize(text.lower())
        
        # Remove punctuation and non-alphabetic tokens
        cleaned_tokens = [
            t for t in tokens 
            if t not in string.punctuation and t.isalpha() and t not in self.stop_words
        ]
        
        return " ".join(cleaned_tokens)

    def extract_keywords(self, texts, top_n=5):
        """Extracts top keywords from a list of texts using TF-IDF."""
        if not texts:
            return []
            
        # Preprocess all texts
        cleaned_texts = [self.clean_text(t) for t in texts]
        
        # Filter out empty strings
        non_empty_indices = [i for i, t in enumerate(cleaned_texts) if t.strip()]
        if not non_empty_indices:
            return [[] for _ in texts]
            
        active_texts = [cleaned_texts[i] for i in non_empty_indices]
        
        try:
            # Using TF-IDF to find important terms per document
            vectorizer = TfidfVectorizer()
            tfidf_matrix = vectorizer.fit_transform(active_texts)
            feature_names = vectorizer.get_feature_names_out()
            
            results = [[] for _ in texts]
            
            for i, idx in enumerate(non_empty_indices):
                # Get the row for this document
                row = tfidf_matrix.getrow(i).toarray()[0]
                # Get indices of top_n values
                top_indices = row.argsort()[-top_n:][::-1]
                # Extract words
                keywords = [feature_names[j] for j in top_indices if row[j] > 0]
                results[idx] = keywords
                
            return results
        except Exception as e:
            print(f"Error during keyword extraction: {e}")
            return [[] for _ in texts]

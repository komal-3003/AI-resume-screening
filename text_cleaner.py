import re

def clean_text(text):
    
    # Remove extra spaces
    text = re.sub(r'\s+', ' ', text)

    # Remove special characters except basic punctuation
    text = re.sub(r'[^a-zA-Z0-9.,@+\-\s]', '', text)

    # Convert to lowercase
    text = text.lower()

    return text.strip()
import string

def preprocess_text(text: str) -> list:
    text = text.lower()
    text = text.translate(str.maketrans('', '', string.punctuation))
    words = [w for w in text.split() if w.strip()]
    return words


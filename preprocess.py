import re

STOPWORDS = {
    "the", "and", "is", "in", "to", "of", "for", "on", "with",
    "a", "an", "by", "at", "from", "as", "that", "this", "it"
}

def preprocess_text(text):
    # 1. Lowercase
    text = text.lower()

    # 2. Remove emails & phone numbers
    text = re.sub(r'\S+@\S+', ' ', text)
    text = re.sub(r'\d{10}', ' ', text)

    # 3. Remove punctuation & special characters
    text = re.sub(r'[^a-z0-9\s\+\#\.]', ' ', text)

    # 4. Tokenize
    tokens = text.split()

    # 5. Remove stopwords
    cleaned_tokens = [word for word in tokens if word not in STOPWORDS]

    return cleaned_tokens

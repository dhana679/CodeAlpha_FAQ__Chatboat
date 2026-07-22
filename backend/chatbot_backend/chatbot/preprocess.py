import nltk

from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize


def clean(text):

    if not text:
        return ""

    try:
        words = word_tokenize(text.lower())

        stop = set(stopwords.words("english"))

        filtered = [
            w for w in words
            if w.isalnum() and w not in stop
        ]

        return " ".join(filtered)

    except LookupError:
        nltk.download("punkt")
        nltk.download("punkt_tab")
        nltk.download("stopwords")

        words = word_tokenize(text.lower())

        stop = set(stopwords.words("english"))

        filtered = [
            w for w in words
            if w.isalnum() and w not in stop
        ]

        return " ".join(filtered)

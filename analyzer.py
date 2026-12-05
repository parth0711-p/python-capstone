import re
from collections import Counter


class TextAnalyzer:
    """Performs basic analysis on a piece of text."""

    def __init__(self, text):
        self.text = text
        self.words = re.findall(r"\b[\w']+\b", text.lower())

    def total_words(self):
        return len(self.words)

    def unique_words(self):
        return len(set(self.words))

    def total_sentences(self):
        parts = re.split(r"[.!?]+", self.text)
        return sum(1 for part in parts if part.strip())

    def word_frequency(self, limit=None):
        counts = Counter(self.words)
        # Sorting by count first and word second keeps the output predictable.
        result = sorted(counts.items(), key=lambda item: (-item[1], item[0]))
        return result[:limit] if limit else result

    def find_palindromes(self):
        found = []
        for word in set(self.words):
            if len(word) > 1 and word == word[::-1]:
                found.append(word)
        return sorted(found)

    def duplicate_sentences(self):
        sentences = re.split(r"[.!?]+", self.text)
        cleaned = []
        for sentence in sentences:
            sentence = " ".join(sentence.lower().split())
            if sentence:
                cleaned.append(sentence)

        counts = Counter(cleaned)
        return sorted(
            [(sentence, count) for sentence, count in counts.items() if count > 1],
            key=lambda item: (-item[1], item[0])
        )

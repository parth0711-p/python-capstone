import re
import numpy as np


class SimilarityChecker:
    """Calculates Jaccard similarity between documents."""

    @staticmethod
    def word_set(text):
        words = re.findall(r"\b[\w']+\b", text.lower())
        return set(words)

    def jaccard_similarity(self, text_one, text_two):
        words_one = self.word_set(text_one)
        words_two = self.word_set(text_two)

        union = words_one | words_two
        if not union:
            return 1.0 if not words_one and not words_two else 0.0

        intersection = words_one & words_two
        return len(intersection) / len(union)

    def similarity_matrix(self, documents):
        count = len(documents)
        matrix = np.zeros((count, count), dtype=float)

        for row in range(count):
            for column in range(count):
                matrix[row, column] = self.jaccard_similarity(
                    documents[row], documents[column]
                )

        return matrix

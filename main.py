from document import Document
from analyzer import TextAnalyzer
from similarity import SimilarityChecker
from visualizer import show_word_chart, show_similarity_heatmap
import os


def print_line():
    print("-" * 55)


def show_menu():
    print("\n          TEXT ANALYZER / MINI PLAGIARISM CHECKER")
    print_line()
    print("1. Analyze a text file")
    print("2. Compare two text files")
    print("3. Compare all files in documents folder")
    print("4. Exit")
    print_line()


def get_file_path():
    path = input("Enter the .txt file path: ").strip().strip('"')
    if not path.lower().endswith(".txt"):
        print("Please choose a .txt file.")
        return None
    if not os.path.isfile(path):
        print("File not found. Check the path and try again.")
        return None
    return path


def analyze_file():
    path = get_file_path()
    if not path:
        return

    doc = Document(path)
    text = doc.read()
    if not text.strip():
        print("This file is empty.")
        return

    analyzer = TextAnalyzer(text)
    print("\nFile:", os.path.basename(path))
    print_line()
    print("Total words       :", analyzer.total_words())
    print("Unique words      :", analyzer.unique_words())
    print("Total sentences   :", analyzer.total_sentences())

    print("\nMost common words:")
    for word, count in analyzer.word_frequency(10):
        print(f"  {word:<18} {count}")

    palindromes = analyzer.find_palindromes()
    print("\nPalindrome words  :", ", ".join(palindromes) if palindromes else "None found")

    duplicates = analyzer.duplicate_sentences()
    print("\nDuplicate sentences:")
    if duplicates:
        for sentence, count in duplicates:
            print(f"  ({count} times) {sentence}")
    else:
        print("  No duplicate sentences found.")

    choice = input("\nShow top-20 word chart? (y/n): ").strip().lower()
    if choice == "y":
        show_word_chart(analyzer.word_frequency(20))


def compare_two_files():
    print("First file")
    first_path = get_file_path()
    if not first_path:
        return
    print("Second file")
    second_path = get_file_path()
    if not second_path:
        return

    first = Document(first_path)
    second = Document(second_path)
    checker = SimilarityChecker()
    score = checker.jaccard_similarity(first.read(), second.read())

    print("\nComparison result")
    print_line()
    print("File 1:", os.path.basename(first_path))
    print("File 2:", os.path.basename(second_path))
    print(f"Jaccard similarity: {score * 100:.2f}%")
    print("Note: This is a basic word-set comparison, not a final plagiarism verdict.")


def compare_folder():
    folder = "documents"
    names = [name for name in os.listdir(folder) if name.lower().endswith(".txt")]
    if len(names) < 2:
        print("Add at least two .txt files inside the documents folder first.")
        return

    documents = []
    labels = []
    for name in sorted(names):
        doc = Document(os.path.join(folder, name))
        documents.append(doc.read())
        labels.append(name)

    checker = SimilarityChecker()
    matrix = checker.similarity_matrix(documents)
    print("\nSimilarity matrix (percentage)")
    print_line()
    print(" " * 18 + " ".join(f"{i + 1:>8}" for i in range(len(labels))))
    for i, label in enumerate(labels):
        values = " ".join(f"{value * 100:7.1f}%" for value in matrix[i])
        print(f"{i + 1}. {label[:14]:<14} {values}")

    choice = input("\nShow similarity heatmap? (y/n): ").strip().lower()
    if choice == "y":
        show_similarity_heatmap(matrix, labels)


def main():
    while True:
        show_menu()
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            analyze_file()
        elif choice == "2":
            compare_two_files()
        elif choice == "3":
            compare_folder()
        elif choice == "4":
            print("Thanks for using Text Analyzer. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3 or 4.")


if __name__ == "__main__":
    main()

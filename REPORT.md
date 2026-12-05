# Project Report: Text Analyzer / Mini Plagiarism Checker

## Aim
To create a Python program that reads text documents, finds common text patterns and checks how similar two or more documents are.

## Concepts used
- Strings and string methods
- Regular expressions (`re`)
- Lists, sets and dictionaries
- `Counter` from `collections`
- Classes and objects
- File handling
- Set intersection and union
- NumPy arrays
- Matplotlib and Seaborn charts

## Working
The `Document` class opens a text file and returns its contents. The `TextAnalyzer` class processes the text to count words, find palindrome words and identify duplicate sentences. The `SimilarityChecker` class creates sets of words and calculates Jaccard similarity. For multiple files, it stores the pair-wise scores in a NumPy array. The visualizer module displays the results as charts.

## Limitations
The similarity check compares unique words only. It does not detect copied meaning, changed word order or paraphrased content. The result is an indication of word overlap, not a formal plagiarism decision.

## Conclusion
The project combines Python string handling, file handling, classes, sets and basic data visualization in one terminal-based application.

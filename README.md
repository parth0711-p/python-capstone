# Text Analyzer / Mini Plagiarism Checker

A small Python project that reads text files and checks a few useful text patterns. It can count words, find palindrome words, detect repeated sentences and compare documents using Jaccard similarity.

## What it can do

- Read `.txt` files with a `Document` class.
- Show total words, unique words and sentence count.
- Display the most common words.
- Find palindrome words such as `level` and `madam`.
- Find sentences repeated in the same file.
- Compare two files using Jaccard similarity.
- Build a NumPy similarity matrix for files in the `documents` folder.
- Draw a top-20 word chart and a Seaborn heatmap.

## Requirements

Python 3.9 or newer is recommended.

Install the libraries:

```bash
pip install -r requirements.txt
```

## Run the program

Open a terminal in the project folder and run:

```bash
python main.py
```

Choose an option from the menu. For options 1 and 2, enter the path of a `.txt` file. For option 3, keep at least two `.txt` files in the `documents` folder.

## Example files

Three small sample text files are included in the `documents` folder. You can edit them or add your own text files.

## How Jaccard similarity works

The program converts each document into a set of unique words.

Jaccard similarity = number of common words / number of words in the combined set.

A result closer to 1 means the two word sets have more words in common. This simple method does not understand meaning, sentence order or paraphrasing, so it should be treated as a basic similarity check and not proof of plagiarism.

## Project files

- `main.py` - menu and program flow
- `document.py` - reads text files
- `analyzer.py` - text analysis functions
- `similarity.py` - Jaccard similarity and NumPy matrix
- `visualizer.py` - charts and heatmap
- `documents/` - sample text files
- `output/` - saved charts

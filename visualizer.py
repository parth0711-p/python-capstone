import matplotlib.pyplot as plt
import seaborn as sns


def show_word_chart(word_counts):
    if not word_counts:
        print("There are no words to display.")
        return

    words = [item[0] for item in word_counts]
    counts = [item[1] for item in word_counts]

    plt.figure(figsize=(10, 6))
    plt.bar(words, counts)
    plt.title("Top 20 Most Used Words")
    plt.xlabel("Words")
    plt.ylabel("Frequency")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig("output/top_words.png")
    print("Chart saved at output/top_words.png")
    plt.show()


def show_similarity_heatmap(matrix, labels):
    plt.figure(figsize=(8, 6))
    sns.heatmap(
        matrix,
        annot=True,
        fmt=".2f",
        cmap="YlGnBu",
        xticklabels=labels,
        yticklabels=labels,
        vmin=0,
        vmax=1
    )
    plt.title("Document Similarity Heatmap")
    plt.tight_layout()
    plt.savefig("output/similarity_heatmap.png")
    print("Heatmap saved at output/similarity_heatmap.png")
    plt.show()

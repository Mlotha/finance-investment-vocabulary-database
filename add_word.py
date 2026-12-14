import csv

print("\n=== Add Vocabulary Word ===\n")

word = input("Word: ")
word_type = input("Type: ")
definition = input("Definition: ")
example = input("Example Sentence: ")
synonyms = input("Synonyms: ")
category = input("Category: ")

with open(
    "master_vocabulary.csv",
    mode="a",
    newline="",
    encoding="utf-8"
) as file:

    writer = csv.writer(file)

    writer.writerow([
        word,
        word_type,
        definition,
        example,
        synonyms,
        category
    ])

print("\nWord added successfully!")
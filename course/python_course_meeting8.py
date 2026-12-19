
#Exercise 1: File Line, Word & Character Counter

#Write a program that counts and prints the number of lines, words, and characters in each file named on the command line (sys.argv[1:]).

import sys

file_paths = sys.argv[1:]

if not file_paths:
    print("Usage: python counter.py <file1> [file2 ...]")
else:
    for path in file_paths:
        try:
            lines = 0
            words = 0
            chars = 0

            with open(path, "r", encoding="utf-8", errors="replace") as f:
                for line in f:
                    lines += 1
                    words += len(line.split())
                    chars += len(line)

            print(f"{path}: {lines} lines, {words} words, {chars} characters")
        except OSError as exc:
            print(f"{path}: Error reading file ({exc})")



#Exercise 2: Optional `-t` Total Flag

#Revise Exercise 1 so that if the optional first command-line argument is '-t', the program prints ONLY the combined total number of lines, words, and characters across all files.

import sys

args = sys.argv[1:]
show_total_only = False

if args and args[0] == "-t":
    show_total_only = True
    file_paths = args[1:]
else:
    file_paths = args

if not file_paths:
    print("Usage: python counter.py [-t] <file1> [file2 ...]")
else:
    total_lines = 0
    total_words = 0
    total_chars = 0

    for path in file_paths:
        try:
            lines = 0
            words = 0
            chars = 0

            with open(path, "r", encoding="utf-8", errors="replace") as f:
                for line in f:
                    lines += 1
                    words += len(line.split())
                    chars += len(line)

            total_lines += lines
            total_words += words
            total_chars += chars

            if not show_total_only:
                print(f"{path}: {lines} lines, {words} words, {chars} characters")
        except OSError as exc:
            if not show_total_only:
                print(f"{path}: Error reading file ({exc})")

    if show_total_only:
        print(f"Total: {total_lines} lines, {total_words} words, {total_chars} characters")



#Exercise 3: Interactive File Copy Program

#Prompt the user for an input filename and an output filename. Open the input file in 'r' mode and the output file in 'w' mode, read line-by-line (readline()), and write each line to the output file.
input_path = input("Enter input filename: ").strip()
output_path = input("Enter output filename: ").strip()

try:
    with open(input_path, "r", encoding="utf-8", errors="replace") as infile, open(
        output_path, "w", encoding="utf-8"
    ) as outfile:
        line = infile.readline()
        while line:
            outfile.write(line)
            line = infile.readline()

    print(f"Copied '{input_path}' to '{output_path}' successfully.")
except OSError as exc:
    print(f"Error copying file: {exc}")



#Exercise 4: Command-Line File Copy with Fallback

#Rewrite Exercise 3 so the input and output filenames are taken from command-line arguments if 2 arguments are supplied—otherwise, fall back to prompting the user with input().
import sys

args = sys.argv[1:]

if len(args) == 2:
    input_path, output_path = args
else:
    input_path = input("Enter input filename: ").strip()
    output_path = input("Enter output filename: ").strip()

try:
    with open(input_path, "r", encoding="utf-8", errors="replace") as infile, open(
        output_path, "w", encoding="utf-8"
    ) as outfile:
        line = infile.readline()
        while line:
            outfile.write(line)
            line = infile.readline()

    print(f"Copied '{input_path}' to '{output_path}' successfully.")
except OSError as exc:
    print(f"Error copying file: {exc}")



#Exercise 5: Crash-Proof File Copy (OSError Handling)

#Add try/except exception handling to Exercise 4 so that if opening either file fails, an OSError exception is caught gracefully and the program prints an error message and exits cleanly.
import sys

args = sys.argv[1:]

if len(args) == 2:
    input_path, output_path = args
else:
    input_path = input("Enter input filename: ").strip()
    output_path = input("Enter output filename: ").strip()

try:
    infile = open(input_path, "r", encoding="utf-8", errors="replace")
except OSError as exc:
    print(f"Error: Cannot open input file '{input_path}' ({exc}).")
    sys.exit(1)

try:
    with infile, open(output_path, "w", encoding="utf-8") as outfile:
        line = infile.readline()
        while line:
            outfile.write(line)
            line = infile.readline()
except OSError as exc:
    print(f"Error: Failed to write or copy to output file '{output_path}' ({exc}).")
    sys.exit(1)

print(f"Copied '{input_path}' to '{output_path}' successfully.")



#Exercise 6: Common Names Across Two Files

#Create two text files with one name per line. Read both files passed on the command line and print ONLY the names that appear in both files.

import sys

args = sys.argv[1:]

if len(args) != 2:
    print("Usage: python common_names.py <file1.txt> <file2.txt>")
    sys.exit(1)

file1_path, file2_path = args

try:
    with open(file1_path, "r", encoding="utf-8", errors="replace") as f1:
        names1 = {line.strip() for line in f1 if line.strip()}

    with open(file2_path, "r", encoding="utf-8", errors="replace") as f2:
        names2 = {line.strip() for line in f2 if line.strip()}
except OSError as exc:
    print(f"Error reading files: {exc}")
    sys.exit(1)

common_names = sorted(names1 & names2)

for name in common_names:
    print(name)


#Exercise 7: Multi-File Name Frequency Counter

#Read multiple name files passed on the command line (e.g., names_a.txt to names_d.txt) and print how many total times each name occurs across all files.
import sys

file_paths = sys.argv[1:]

if not file_paths:
    print("Usage: python name_counts.py <file1.txt> <file2.txt> ...")
    sys.exit(1)

counts = {}

for path in file_paths:
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as f:
            for line in f:
                name = line.strip()
                if name:
                    counts[name] = counts.get(name, 0) + 1
    except OSError as exc:
        print(f"Error reading '{path}': {exc}")
        sys.exit(1)

for name in sorted(counts):
    print(f"{name}: {counts[name]}")




#JSON Exercise 1: Interactive Book Lookup (`books.json`)

#Write a program that reads books.json using json.load(). Repeatedly prompt the user for a book title until they enter 'q' to quit. If the title exists in the JSON data, print all details for that book (year, pages, language, author, country); otherwise, print a clear 'not found' message.
import json
import sys

try:
    with open("books.json", "r", encoding="utf-8") as f:
        books = json.load(f)
except OSError as exc:
    print(f"Error reading books.json: {exc}")
    sys.exit(1)
except json.JSONDecodeError as exc:
    print(f"Invalid JSON in books.json: {exc}")
    sys.exit(1)

while True:
    query = input("Enter book title (or 'q' to quit): ").strip()

    if query.lower() == "q":
        print("Goodbye!")
        break

    if not query:
        print("Please enter a book title or 'q' to quit.")
        continue

    matched_books = [
        book for book in books
        if str(book.get("title", "")).strip().lower() == query.lower()
    ]

    if matched_books:
        for book in matched_books:
            print("-" * 35)
            print(f"Title   : {book.get('title', 'N/A')}")
            print(f"Author  : {book.get('author', 'N/A')}")
            print(f"Country : {book.get('country', 'N/A')}")
            print(f"Language: {book.get('language', 'N/A')}")
            print(f"Year    : {book.get('year', 'N/A')}")
            print(f"Pages   : {book.get('pages', 'N/A')}")
        print("-" * 35)
    else:
        print(f"Book '{query}' not found.")



#JSON Exercise 2: Word Frequency Exporter (Tab-Indented JSON)

#Read the text file 'cyclone', count the frequency of each word in a dictionary (word -> count), and save the dictionary to a JSON file using tab characters for indentation (indent='\t'). Also display the single word that appeared most often (e.g., "'the' occurred 93 times").
import json
import sys

try:
    with open("cyclone", "r", encoding="utf-8", errors="replace") as f:
        word_counts = {}
        for line in f:
            for word in line.split():
                cleaned_word = word.strip(".,!?;:\"'()[]{}<>").lower()
                if cleaned_word:
                    word_counts[cleaned_word] = word_counts.get(cleaned_word, 0) + 1
except OSError as exc:
    print(f"Error reading 'cyclone': {exc}")
    sys.exit(1)

try:
    with open("cyclone_word_counts.json", "w", encoding="utf-8") as out:
        json.dump(word_counts, out, indent="\t", ensure_ascii=False)
except OSError as exc:
    print(f"Error writing JSON file: {exc}")
    sys.exit(1)

if word_counts:
    top_word, top_count = max(word_counts.items(), key=lambda item: item[1])
    print(f"'{top_word}' occurred {top_count} times")
else:
    print("No words found in 'cyclone'.")

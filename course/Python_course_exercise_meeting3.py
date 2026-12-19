
#Exercise 1: Combine Days of the Week (Lists)

#Given first = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"] and second = ["day", "day", "sday", "nesday", "rsday", "day", "urday"], concatenate them by index into a new list: ["Sunday", "Monday", ..., "Saturday"].
first = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
second = ["day", "day", "sday", "nesday", "rsday", "day", "urday"]
combined = [first[i] + second[i] for i in range(len(first))]
print("Combined days of the week:", combined)


#Exercise 2: Number Collector & Sum (Lists)

#Create a loop asking the user to enter a number until they type 'end'. Store each number in a list. When finished, print the list on line 1 and the sum of its elements on line 2.
numbers = []
while True:
    user_input = input("Please enter a number (or 'end' to finish): ")
    if user_input == 'end':
        break
    numbers.append(int(user_input))

print("Numbers entered:", numbers)
print("Sum of numbers:", sum(numbers))


#Exercise 3: Duplicate Tracker (Sets)

#Loop asking the user for numbers until they type 'end'. Add each number to a set. If the number is already in the set, increment a duplicate counter instead. Print the final set and how many duplicates were skipped.
numbers = []
duplicates = 0
number_set = set()

while True:
    user_input = input("Please enter a number (or 'end' to finish): ")
    if user_input == 'end':
        break
    num = int(user_input)
    if num in number_set:
        duplicates += 1
    else:
        number_set.add(num)

print("Final set:", number_set)
print("Number of duplicates skipped:", duplicates)


#Exercise 4: Unique Words Counter (Sets + Sorting)

#Repeatedly ask the user for lines of text until they type 'end'. Split each line into words and add them to a single set. At the end, print all unique words sorted alphabetically and the total count of unique words.

unique_words = set()

while True:
    user_input = input("Please enter a line of text (or 'end' to finish): ")
    if user_input == 'end':
        break
    words = user_input.split()
    unique_words.update(words)

print("Unique words sorted alphabetically:")
for word in sorted(unique_words):
    print(word)

print("Total count of unique words:", len(unique_words))



#Exercise 5: Digits to Words Translator (Dictionaries)

#Create a dictionary mapping digits '0'–'9' to words ('zero', 'one', 'two', ..., 'nine'). Ask the user to enter a number (e.g., 1437) and print its words on one line (one four three seven).

digit_to_word = {
    '0': 'zero',
    '1': 'one',
    '2': 'two',
    '3': 'three',
    '4': 'four',
    '5': 'five',
    '6': 'six',
    '7': 'seven',
    '8': 'eight',
    '9': 'nine'
}

user_number = input("Please enter a number: ")
words = [digit_to_word[digit] for digit in user_number]
print(" ".join(words))



#Exercise 6: Word Frequency Counter (Dictionaries + Custom Sort)

#Upgrade Exercise 4 using a dictionary where keys = words and values = how many times each word appeared. Print the results sorted by word (alphabetically), then sorted by count (frequency)!
word_freq = {}
while True:
    user_input = input("Please enter a line of text (or 'end' to finish): ")
    if user_input == 'end':
        break
    words = user_input.split()
    for word in words:
        word_freq[word] = word_freq.get(word, 0) + 1

print("Results sorted by word (alphabetically):")
for word in sorted(word_freq):
    print(f"{word}: {word_freq[word]}")

print("Results sorted by count (frequency):")
for word, freq in sorted(word_freq.items(), key=lambda x: x[1], reverse=True):
    print(f"{word}: {freq}")
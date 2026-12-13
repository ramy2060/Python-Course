
#Exercise 4: First & Last Character Stats

#Ask the user for a sentence. Print the first character and how many times it appears, then print the last character and how many times it appears.
sentence = input("Enter a sentence: ")
first_char = sentence[0]
last_char = sentence[-1]
print(f"First character: {first_char}")
print(f"Times it appears: {sentence.count(first_char)}")
print(f"Last character: {last_char}")
print(f"Times it appears: {sentence.count(last_char)}")

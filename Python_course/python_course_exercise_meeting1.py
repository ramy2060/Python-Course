
#Exercise 1: Character Counter

#Ask the user to enter a string of text. Print the original text on line 1, and the number of characters entered on line 2. (Hint: use len())
txt=input("Please enter a string of text: ")
print("Original text:", txt)
print("Number of characters:", len(txt))


#Exercise 2: Name & Initials

#Prompt twice: first for the user's first name, second for their last name. Print the full name on line 1, and their initials (e.g., J.S.) on line 2.
first_name = input("Please enter your first name: ")
last_name = input("Please enter your last name: ")
print("Full name:", first_name + " " + last_name)
print("Initials:", first_name[0].upper() + "." + last_name[0].upper() + ".")


#Exercise 3: Text Inspector

#Accept a string from the user and print: (1) Does it end with a period '.'? (2) Are all characters alphabetic? (3) Is 'x' in the string? Finally, print a new version with every 'e' replaced by 'E'.
txt = input("Please enter a string of text: ")
print("Does it end with a period?", txt.endswith('.'))
print("Are all characters alphabetic?", txt.isalpha())
print("Is 'x' in the string?", 'x' in txt)
print("New version with 'e' replaced by 'E':", txt.replace('e', 'E'))


#Exercise 4: First & Last Character Stats

#Ask the user for a sentence. Print the first character and how many times it appears, then print the last character and how many times it appears.
sentence = input("Please enter a sentence: ")
first_char = sentence[0]
last_char = sentence[-1]
print("First character:", first_char)
print("How many times it appears:", sentence.count(first_char))
print("Last character:", last_char)
print("How many times it appears:", sentence.count(last_char))


#Exercise 5: Circle Area Calculator

#Prompt the user to enter the radius of a circle. Calculate and print the area using Area = 3.14159 * r². (Remember: radius can be a decimal!).
radius = float(input("Please enter the radius of the circle: "))
area = 3.14159 * radius ** 2
print("Area of the circle:", area)


#Exercise 6: Multiplier & Crash Tester

#Prompt twice for an integer and print their product. Next, test entering a decimal (e.g., 2.5) and then text (e.g., 'abc'). Observe what happens and why!

num1 = int(input("Please enter the first integer: "))
num2 = int(input("Please enter the second integer: "))
print("Product:", num1 * num2)


#Exercise 7: Word Repeater

#Prompt the user for a string and then for a whole number. Use the repetition operator (*) to print the repeated string (e.g., 'hello' and 3 → 'hellohellohello').
word = input("Please enter a string: ")
times = int(input("Please enter a whole number: "))
print("Repeated string:", word * times)


#Exercise 8: Power Calculator

#Prompt twice for a number: the first is the base, the second is the exponent. Calculate and print base raised to the exponent (base ** exponent).
base = float(input("Please enter the base: "))
exponent = float(input("Please enter the exponent: "))
print("Result:", base ** exponent)
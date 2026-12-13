
#Exercise 3: Text Inspector

#Accept a string from the user and print: (1) Does it end with a period '.'? (2) Are all characters alphabetic? (3) Is 'x' in the string? Finally, print a new version with every 'e' replaced by 'E'.
text = input("Enter a string of text: ")
print(text.endswith('.'))
print(text.isalpha())
print('x' in text)
print(text.replace('e', 'E'))
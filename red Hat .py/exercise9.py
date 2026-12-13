
#Exercise 1: Integer Checker

#Prompt the user for a lucky number. Print a message if the input is NOT an integer (Hint: check .isdigit() or handle signs).
lucky_number = input("Enter your lucky number: ")
if lucky_number.isdigit():
    print("Thank you for entering an integer!")
else:
    print("That's not an integer!")
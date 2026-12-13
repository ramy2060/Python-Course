
#Exercise 2: Digit Counter

#Extend Exercise 1: if the entered value IS a valid integer, also print how many digits are in that number.
integer_input = input("Enter a lucky number: ")
if integer_input.isdigit():
    print("Thank you for entering an integer!")
    print("The number of digits in your lucky number is:", len(integer_input))
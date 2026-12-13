
#Exercise 3: Compare Two Numbers

#Prompt twice for an integer. Print the larger of the two numbers, or print a message indicating they are equal.
number1 = int(input("Enter the first integer: "))
number2 = int(input("Enter the second integer: "))
if number1 > number2:
    print(f"The larger number is: {number1}")
elif number2 > number1:
    print(f"The larger number is: {number2}")
else:
    print("Both numbers are equal.")
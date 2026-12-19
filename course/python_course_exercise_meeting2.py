
#Exercise 1: Integer Checker

#Prompt the user for a lucky number. Print a message if the input is NOT an integer (Hint: check .isdigit() or handle signs).
lucky_number = input("Please enter your lucky number: ")
if lucky_number.isdigit():
    print("Thank you for entering an integer!")
else:
    print("That's not an integer!")


#Exercise 2: Digit Counter

#Extend Exercise 1: if the entered value IS a valid integer, also print how many digits are in that number.
lucky_number = input("Please enter your lucky number: ")
if lucky_number.isdigit():
    print("Thank you for entering an integer!")
    print("Number of digits:", len(lucky_number))
else:
    print("That's not an integer!")



#Exercise 3: Compare Two Numbers

#Prompt twice for an integer. Print the larger of the two numbers, or print a message indicating they are equal.

num1 = int(input("Please enter the first integer: "))
num2 = int(input("Please enter the second integer: "))

if num1 > num2:
    print("The larger number is:", num1)
elif num2 > num1:
    print("The larger number is:", num2)
else:
    print("Both numbers are equal.")


#Exercise 4: Inclusive Range Sum

#Prompt twice for an integer (e.g., 10 and 15). Calculate and print the sum of all integers between them inclusively (10+11+12+13+14+15 = 75).
num1 = int(input("Please enter the first integer: "))
num2 = int(input("Please enter the second integer: "))

# Ensure num1 is the smaller number
if num1 > num2:
    num1, num2 = num2, num1

# Calculate the sum of integers between num1 and num2 (inclusive)
total = sum(range(num1, num2 + 1))
print("The sum of integers between", num1, "and", num2, "is:", total)



#Exercise 5: Filter Positive Numbers

#Ask the user to enter multiple numbers on one line separated by spaces. Split them into a list, loop through them, and display only numbers > 0.

numbers = input("Please enter multiple numbers separated by spaces: ").split()
for num in numbers:
    if int(num) > 0:
        print(num)



#Exercise 6: Custom Range Printer

#Ask the user for three integers: lower limit, higher limit, and step. Use range() to print numbers from low to high (inclusive) with that step.
lower_limit = int(input("Please enter the lower limit: "))
higher_limit = int(input("Please enter the higher limit: "))
step = int(input("Please enter the step: "))

for num in range(lower_limit, higher_limit + 1, step):
    print(num)


#Exercise 7: Number Grid (0 to 49)

#Use range() to print numbers from 0 to 49 in 5 aligned rows of 10 numbers each (0–9 on row 1, 10–19 on row 2, etc.).

for i in range(0, 50):
    print(f"{i:2}", end=' ')
    if (i + 1) % 10 == 0:
        print()  # New line after every 10 numbers


#Exercise 8: Smart Range Sum (Challenge)

#Upgrade Exercise 4 so it works even if the first number is bigger than the second (e.g., 15 and 10 still gives 75!).
num1 = int(input("Please enter the first integer: "))
num2 = int(input("Please enter the second integer: "))

# Ensure num1 is the smaller number
if num1 > num2:
    num1, num2 = num2, num1

# Calculate the sum of integers between num1 and num2 (inclusive)
total = sum(range(num1, num2 + 1))
print("The sum of integers between", num1, "and", num2, "is:", total)


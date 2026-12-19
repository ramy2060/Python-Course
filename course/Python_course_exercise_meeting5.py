
#Exercise 1: Your First Custom Module

#Define a few utility functions and place them in a module file (e.g., my_utils.py). Then, write a separate Python program that imports the module and calls those functions.
import sys


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

sum_result = add(a, b)
difference_result = subtract(a, b)

print(f"Sum of {a} and {b} is: {sum_result}")
print(f"Difference of {a} and {b} is: {difference_result}")



#Exercise 2: Handling Same-Named Functions Across Modules

#Create a second module file containing a function with the EXACT SAME NAME (but different behavior) as one in Exercise 1. In a third main application file, import BOTH modules and successfully call all functions from both without name collisions!




#Exercise 3: Command-Line Argument Sorter

#Write a program using sys.argv that reads all command-line arguments passed by the user (excluding the script name), sorts them, and prints the sorted result.


arguments = sys.argv[1:]  # Exclude the script name
arguments.sort()
print("Sorted arguments:", arguments)



#Exercise 4: Command-Line Sum & Average Calculator

#Write a program using sys.argv that converts numeric command-line arguments into numbers, then calculates and prints both their total sum and their average value.


numbers = [float(arg) for arg in sys.argv[1:]]
total = sum(numbers)
average = total / len(numbers) if numbers else 0
print(f"Sum: {total}, Average: {average}")

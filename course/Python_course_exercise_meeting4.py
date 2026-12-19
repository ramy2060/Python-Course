
#Ex 1: Positive Integer Validator

#Write a function that prompts for a positive integer. Return the number if valid, or 0 if invalid. Let the main program print the error message when 0 is returned.
def get_positive_integer():
    user_input = input("Please enter a positive integer: ")
    if user_input.isdigit() and int(user_input) > 0:
        return int(user_input)
    else:
        return 0

# Main program
num = get_positive_integer()
if num == 0:
    print("Error: Invalid input. Please enter a positive integer.")
else:
    print(f"You entered: {num}")



#Ex 2: Right-Aligned Text Formatter

#Write a function that takes a collection of strings and returns the length of the longest string. Use that width to print all strings right-justified (.rjust()).
def right_align_text(strings):
    max_length = max(len(s) for s in strings)
    for s in strings:
        print(s.rjust(max_length))
# Main program
strings = ["apple", "banana", "cherry", "date"]
right_align_text(strings)


#Ex 3: Variable Arguments Sum (*args)

#Write a custom sum function that accepts any number of positional numeric arguments (*args) and returns their total.


def custom_sum(*args):
    return sum(args)
# Main program
total = custom_sum(1, 2, 3, 4, 5)
print(f"Total: {total}")



#Ex 4: Sum & Average Tuple

#Upgrade Exercise 3 so the function returns a 2-item tuple: (total_sum, average) of all arguments passed.
def custom_sum_and_average(*args):
    total = sum(args)
    average = total / len(args) if args else 0
    return (total, average)

# Main program
total, average = custom_sum_and_average(1, 2, 3, 4, 5)
print(f"Total: {total}, Average: {average}")


#Ex 5: Modular Menu Calculator

#Display a menu (1. Add, 2. Subtract, 3. Multiply, 4. Divide, 5. Quit). Implement each math operation as its own separate function!

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Division by zero is not allowed."
    return a / b

# Main program
while True:
    print("\nMenu:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Quit")

    choice = input("Enter your choice (1-5): ")

    if choice == "5":
        print("Goodbye!")
        break

    if choice in ["1", "2", "3", "4"]:
        try:
            num1 = float(input("Enter the first number: "))
            num2 = float(input("Enter the second number: "))
        except ValueError:
            print("Error: Please enter valid numbers.")
            continue

        if choice == "1":
            result = add(num1, num2)
        elif choice == "2":
            result = subtract(num1, num2)
        elif choice == "3":
            result = multiply(num1, num2)
        elif choice == "4":
            result = divide(num1, num2)

        print(f"Result: {result}")
    else:
        print("Error: Invalid choice. Please enter a number between 1 and 5.")



#Ex 6: Filter Positive Numbers

#Write a function that receives a list as its only parameter and returns a NEW list containing only the positive numbers (> 0).
def filter_positive_numbers(numbers):
    return [n for n in numbers if n > 0]

# Main program
original_list = [-2, -1, 0, 1, 2, 3, 4, 5]
positive_list = filter_positive_numbers(original_list)
print(f"Original list: {original_list}")
print(f"Positive numbers: {positive_list}")



#Ex 7: Count Greater Than Threshold

#Write a function that returns how many values in *args are strictly greater than num (e.g., positive(5, -10, 10, -20, 30, num=0) → 3).
def count_greater_than_threshold(*args, num=0):
    return sum(1 for n in args if n > num)

# Main program
count = count_greater_than_threshold(5, -10, 10, -20, 30, num=0)
print(f"Count of numbers greater than 0: {count}")


#Ex 8: Nested Adder (Outer Params)

#Write an outer(a, b) function that returns an inner() function. Calling inner() returns the sum a + b.


def outer(a, b):
    def inner():
        return a + b
    return inner

# Main program
add_function = outer(5, 10)
print(f"Result: {add_function()}")


#Ex 9: Nested Adder (Inner Params)

#Rewrite Ex 8 so outer() takes NO parameters, and the returned inner(a, b) function takes the two integers and returns their sum.
def outer():
    def inner(a, b):
        return a + b
    return inner

# Main program
add_function = outer()
print(f"Result: {add_function(5, 10)}")


#Ex 10: Nested Lambda Adder

#Rewrite Ex 8 or Ex 9 so the returned inner function is written as a one-line lambda expression!


def outer():
    return lambda a, b: a + b

# Main program
add_function = outer() 
print(f"Result: {add_function(5, 10)}")


#Exercise 11: Common Elements Finder

#Write and test a function that takes two lists as parameters and returns a new list containing only the elements that are common to both lists.
def find_common_elements(list1, list2):
    return [element for element in list1 if element in list2]

# Main program
list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7, 8]
common_elements = find_common_elements(list1, list2)
print(f"Common elements: {common_elements}")


#Exercise 12: Dictionary Value Booster

#Write and test a function that takes a number and a dictionary, and adds that number to every value inside the dictionary in place (assume all values are numbers).
def boost_dictionary_values(number, dictionary):
    for key in dictionary:
        dictionary[key] += number

# Main program
my_dict = {"a": 1, "b": 2, "c": 3}
print(f"Original dictionary: {my_dict}")
boost_dictionary_values(5, my_dict)
print(f"Dictionary after boosting: {my_dict}")


#Exercise 13: Nth Occurrence Finder (Challenge)

#Write a function taking 3 parameters: (a_list, target, occurrence_num) that returns the index of the 1st, 2nd, or Nth occurrence of target in the list—and raises ValueError if not found!
def find_nth_occurrence(a_list, target, occurrence_num):
    count = 0
    for index, value in enumerate(a_list):
        if value == target:
            count += 1
            if count == occurrence_num:
                return index
    raise ValueError(f"{occurrence_num} occurrence of {target} not found in the list.")

# Main program
my_list = [1, 2, 3, 2, 4, 2, 5]
try:
    index = find_nth_occurrence(my_list, 2, 3)
    print(f"The index of the 3rd occurrence of 2 is: {index}")
except ValueError as e:
    print(e)
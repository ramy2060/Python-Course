
#Exercise 1: Safe List Index Lookup (ValueError & IndexError)

#Create a list of 10 numbers. In a loop, prompt the user for a number, use it as an index into the list, and print the value at that index. Exit when the user enters 'end'. Gracefully handle both non-numeric input (ValueError) and out-of-range indices (IndexError).

numbers = [i for i in range(10)]
while True:
    user_input = input("Enter an index (0-9) or 'end' to finish: ")
    if user_input.lower() == 'end':
        break
    try:
        index = int(user_input)
        print(f"Value at index {index}: {numbers[index]}")
    except ValueError:
        print("Error: Please enter a valid integer.")
    except IndexError:
        print("Error: Index out of range. Please enter a number between 0 and 9.")


#Exercise 2: Blocking Negative Indices with `raise IndexError`

#Test Exercise 1 again using negative numbers as indices (which Python normally allows from the end of a list). Modify your code to reject negative numbers as valid subscripts by explicitly raising an IndexError exception whenever index < 0.

test_numbers = [i for i in range(10)]
while True:
    user_input = input("Enter an index (0-9) or 'end' to finish: ")
    if user_input.lower() == 'end':
        break
    try:
        index = int(user_input)
        if index < 0:
            raise IndexError("Negative indices are not allowed.")
        print(f"Value at index {index}: {test_numbers[index]}")
    except ValueError:
        print("Error: Please enter a valid integer.")
    except IndexError as e:
        print(f"Error: {e}. Please enter a number between 0 and 9.")


#Exercise 3: Bulletproof Integer Summer (ValueError, KeyboardInterrupt & EOFError)

#Write a loop that prompts the user for integers and sums them up. Handle blank lines or non-integer inputs (ValueError) without crashing. Trap Ctrl+C (KeyboardInterrupt) with a friendly message, and trap Ctrl+D (Linux) / Ctrl+Z (Windows) (EOFError) to break out of the loop and print the final sum!

total = 0
while True:
    try:
        user_input = input("Enter an integer to add to the sum (or press Ctrl+D/Ctrl+Z to finish): ")
        if user_input == "":
            continue  # Skip blank lines
        total += int(user_input)
    except ValueError:
        print("Error: Please enter a valid integer.")
    except KeyboardInterrupt:
        print("\nKeyboardInterrupt detected. Exiting gracefully.")
        break
    except EOFError:
        print("\nEOF detected. Exiting gracefully.")
        break

print(f"Final sum: {total}")

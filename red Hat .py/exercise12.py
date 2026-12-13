
#Exercise 4: Inclusive Range Sum

#Prompt twice for an integer (e.g., 10 and 15). Calculate and print the sum of all integers between them inclusively (10+11+12+13+14+15 = 75).
start = int(input("Enter the first integer: "))
end = int(input("Enter the second integer: "))
sum_of_integers = sum(range(start, end + 1))
print(f"The sum of integers between {start} and {end} is: {sum_of_integers}")
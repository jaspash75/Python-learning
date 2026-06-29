# program that takes 2 numbers as input from user and prints : 
# The sum, difference, product, quotient and remainder of the 2 numbers 
# Whether the first number is greater than the second number or not

num1 = float(input("Enter first number: ")) # take first number as input and convert to float
num2 = float(input("Enter second number: ")) # take second number as input and convert to float

sum = num1 + num2
print("Sum of 2 numbers is :", sum)

difference = num1 - num2
print("Difference of 2 numbers is :", difference)

product = num1 * num2
print("Product of 2 numbers is :", product)

quotient = num1 / num2
print("Quotient of 2 numbers is :", quotient)

remainder = num1 % num2
print("Remainder of 2 numbers is :", remainder)

is_greater = num1 > num2 # Check if the first number is greater than the second number
print("Is the first number greater than the second number?", is_greater)
#Write a program that takes the total bill amount and the number of friends splitting the bill as input, and then calculates and displays the amount each person should pay.
#also print data type of each variable used in the program.

#Hint: use float() and division operator

total_bill = float(input("Enter the total bill amount: "))
print("Data type of total_bill:", type(total_bill))

num_friends = int(input("Enter the number of friends splitting the bill: "))
print("Data type of num_friends:", type(num_friends))

amount_per_person = total_bill / num_friends
print("Each person should pay:", amount_per_person)
print("Data type of amount_per_person:", type(amount_per_person))





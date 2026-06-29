# Question - Take diameter of a circle as input from user and calculate circumference and area of circle

diameter = float(input("Enter the diameter of the circle:")) #float is used to convert the input string to a floating-point number
radius = diameter / 2
circumference = 2 * 3.14159 * radius

print("Circumference of the circle is:" , circumference)
area = 3.14159 * radius ** 2 # ** is used for exponentiation in python
print("Area of the circle is:" , area)

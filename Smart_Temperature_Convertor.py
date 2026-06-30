# Smart Temperature Converter
# Take input in Celsius and convert it to Fahrenheit, Kelvin.(Use explicit type conversion & arithmetic operations)
#Formula for conversion:
# Fahrenheit = (Celsius * 9/5) + 32
# Kelvin = Celsius + 273.15

Celsius = float(input("Enter temperature in Celsius:"))
Fahrenheit = (Celsius * 9/5) + 32
print("Temperature in Fahrenheit:", Fahrenheit)
Kelvin = Celsius + 273.15
print("Temperature in Kelvin:", Kelvin)

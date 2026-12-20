import math

print("Circle Area and Circumference Calculator\n")

radius = float(input("Enter the Radius of the Circle: "))

# -----------------------

area = math.pi * (radius ** 2)
circumference = 2 * math.pi * radius

# -----------------------

print("-" * 30)
print("Area:", area)
print("Circumference:", circumference)

import math

# Get radius from user
radius = float(input("Radius: "))

# Calculations
diameter = radius * 2
circumference = 2 * math.pi * radius
area = math.pi * radius ** 2
sqrt_area = math.sqrt(area)

# Display results
print()
print("Diameter:", round(diameter, 4))
print("Circumference:", round(circumference, 4))
print("Area:", round(area, 4))
print("Square root of Area:", round(sqrt_area, 4))

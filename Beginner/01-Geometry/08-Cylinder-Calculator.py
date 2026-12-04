import math

print("Cylinder Volume and Surface Area Calculator\n")

radius = float(input("Enter the Radius of the Cylinder: "))
height = float(input("Enter the Height of the Cylinder: "))

# -----------------------

volume = math.pi * (radius ** 2) * height
surface_area = (2 * math.pi * radius * height) + (2 * math.pi * (radius ** 2))

# -----------------------

print("-" * 30)
print("Volume:", volume)
print("Surface Area:", surface_area)

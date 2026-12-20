import math

print("Sphere Volume and Surface Area Calculator\n")

radius = float(input("Enter the Radius of the Sphere: "))

# -----------------------

volume = (4 / 3) * math.pi * (radius ** 3)
surface_area = 4 * math.pi * (radius ** 2)

# -----------------------

print("-" * 30)
print("Volume:", volume)
print("Surface Area:", surface_area)

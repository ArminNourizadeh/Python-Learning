print("Triangle Area and Perimeter Calculator")
print("-" * 40)

side_a = float(input("Enter side A: "))
base = float(input("Enter the base: "))
side_c = float(input("Enter side C: "))
height = float(input("Enter the height perpendicular to the base: "))

if side_a <= 0 or base <= 0 or side_c <= 0 or height <= 0:
    print("Error: All measurements must be greater than zero.")

elif (side_a + base <= side_c or
      side_a + side_c <= base or
      base + side_c <= side_a):
    print("Error: These sides cannot form a triangle.")

else:
    area = (base * height) / 2
    perimeter = side_a + base + side_c

    print("-" * 40)
    print("Area:", round(area, 4))
    print("Perimeter:", round(perimeter, 4))

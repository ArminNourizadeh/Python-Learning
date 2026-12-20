print("Triangle Area and Perimeter Calculator\n")

side_a = float(input("Enter Side A: "))
side_b = float(input("Enter Side B (Base): "))
side_c = float(input("Enter Side C: "))
height = float(input("Enter Height: "))

if side_a <= 0 or side_b <= 0 or side_c <= 0 or height <= 0:
    print("Error: All values must be positive.")

elif (side_a + side_b <= side_c or
      side_a + side_c <= side_b or
      side_b + side_c <= side_a):
    print("Error: These sides cannot form a triangle.")

else:
    area = (side_b * height) / 2
    perimeter = side_a + side_b + side_c

    print("-" * 30)
    print("Area:", area)
    print("Perimeter:", perimeter)

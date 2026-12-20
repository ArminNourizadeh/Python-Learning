print("Trapezoid Area and Perimeter Calculator")
print("-" * 40)

base_1 = float(input("Enter the first parallel base: "))
base_2 = float(input("Enter the second parallel base: "))
side_a = float(input("Enter the first non-parallel side: "))
side_b = float(input("Enter the second non-parallel side: "))
height = float(input("Enter the perpendicular height: "))

if base_1 <= 0 or base_2 <= 0 or side_a <= 0 or side_b <= 0 or height <= 0:
    print("Error: All measurements must be greater than zero.")

elif height > side_a or height > side_b:
    print("Error: Height cannot be longer than either side.")

else:
    area = ((base_1 + base_2) * height) / 2
    perimeter = base_1 + base_2 + side_a + side_b

    print("-" * 40)
    print("Area:", round(area, 4))
    print("Perimeter:", round(perimeter, 4))

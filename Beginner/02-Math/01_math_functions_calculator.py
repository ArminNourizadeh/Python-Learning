print("\nMath Functions Calculator\n")

number = float(input("Enter a number: "))

print("\nResults:")
print("Absolute value:", abs(number))
print("Rounded number:", round(number))
print("Two decimal places:", round(number, 2))

if number >= 0:
    print("Square root:", number ** 0.5)
else:
    print("Square root: Not available for negative numbers")

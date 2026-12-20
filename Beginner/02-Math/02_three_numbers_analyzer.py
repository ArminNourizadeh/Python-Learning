import math

print("Number Analyzer")
print("-" * 30)

num1 = int(input("Enter the first integer: "))
num2 = int(input("Enter the second integer: "))
num3 = int(input("Enter the third integer: "))

largest = max(num1, num2, num3)
smallest = min(num1, num2, num3)

average = (num1 + num2 + num3) / 3

gcd = math.gcd(num1, num2, num3)
lcm = math.lcm(num1, num2, num3)

print("\nResults:")
print("Largest:", largest)
print("Smallest:", smallest)
print("Average:", round(average, 2))
print("GCD:", gcd)
print("LCM:", lcm)

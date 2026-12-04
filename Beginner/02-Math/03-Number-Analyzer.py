import math

num1 = int(input("Number 1: "))
num2 = int(input("Number 2: "))
num3 = int(input("Number 3: "))

largest = max(num1, num2, num3)
smallest = min(num1, num2, num3)
average = round((num1 + num2 + num3) / 3, 2)
gcd = math.gcd(num1, num2, num3)
lcm = math.lcm(num1, num2, num3)

print()
print("Largest:", largest)
print("Smallest:", smallest)
print("Average:", average)
print("GCD:", gcd)
print("LCM:", lcm)

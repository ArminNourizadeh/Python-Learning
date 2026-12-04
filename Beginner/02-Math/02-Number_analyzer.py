import math

# Get three numbers from user
num1 = int(input("Number 1: "))
num2 = int(input("Number 2: "))
num3 = int(input("Number 3: "))

# Find largest and smallest
largest = max(num1, num2, num3)
smallest = min(num1, num2, num3)

# Calculate average
average = (num1 + num2 + num3) / 3
average_rounded = round(average, 2)

# Calculate GCD and LCM
gcd = math.gcd(num1, num2, num3)
lcm = math.lcm(num1, num2, num3)

# Display results
print()
print("Largest:", largest)
print("Smallest:", smallest)
print("Average:", average_rounded)
print("GCD:", gcd)
print("LCM:", lcm)

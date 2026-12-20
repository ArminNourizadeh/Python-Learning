print("BMI Calculator")
print("-" * 30)

# Get and validate weight
weight = float(input("Enter your weight (kg): "))

while not (2.5 <= weight <= 200):
    print("Invalid input! Please try again.")
    weight = float(input("Enter your weight (kg): "))

# ----------------------------------------

# Get and validate height
height = float(input("Enter your height (m): "))

while not (0.4 <= height <= 3):
    print("Invalid input! Please try again.")
    height = float(input("Enter your height (m): "))

# ----------------------------------------

# Calculate BMI
bmi = weight / (height ** 2)

print("-" * 30)
print("Your BMI:", round(bmi, 2))

# Classify BMI
if bmi < 18.5:
    print("Category: Underweight")
elif bmi < 25:
    print("Category: Normal weight")
elif bmi < 30:
    print("Category: Overweight")
else:
    print("Category: Obesity")

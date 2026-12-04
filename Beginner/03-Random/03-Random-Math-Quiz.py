import random

# Generate two random numbers
num1 = random.randint(1, 20)
num2 = random.randint(1, 20)

# Randomly choose an operation
operations = ["+", "-", "*"]
operator = random.choice(operations)

# Calculate the correct answer
if operator == "+":
    correct_answer = num1 + num2
elif operator == "-":
    correct_answer = num1 - num2
else:
    correct_answer = num1 * num2

# Ask the question
print(f"What is {num1} {operator} {num2}?")
user_answer = int(input("Your answer: "))

# Check the answer
print()
if user_answer == correct_answer:
    print("Correct!")
else:
    print("Wrong! The correct answer is", correct_answer)

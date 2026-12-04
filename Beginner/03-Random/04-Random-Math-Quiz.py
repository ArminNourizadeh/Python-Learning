import random

score = 0
total_questions = 5

for i in range(1, total_questions + 1):
    num1 = random.randint(1, 20)
    num2 = random.randint(1, 20)
    operator = random.choice(["+", "-", "*"])

    if operator == "+":
        correct_answer = num1 + num2
    elif operator == "-":
        correct_answer = num1 - num2
    else:
        correct_answer = num1 * num2

    print(f"Question {i}: What is {num1} {operator} {num2}?")
    user_answer = int(input("Your answer: "))

    if user_answer == correct_answer:
        print("Correct!\n")
        score += 1
    else:
        print(f"Wrong! The correct answer is {correct_answer}\n")

percentage = round((score / total_questions) * 100, 2)

print("----- Result -----")
print(f"Score: {score} out of {total_questions}")
print(f"Percentage: {percentage}%")

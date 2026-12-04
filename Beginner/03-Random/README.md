# 01 - Dice Roller

## Description
This Python program simulates rolling a six-sided dice using the `random` module.

After generating a random number between 1 and 6, the program checks whether the result is even or odd.

## Concepts Used
- `import random` – Importing the random module.
- `random.randint(1, 6)` – Generating a random integer between 1 and 6.
- `if / else` – Making decisions based on a condition.
- `%` (Modulo Operator) – Checking whether a number is even or odd.
- `print()` – Displaying the results.

## How It Works
1. The program displays a rolling message.
2. It generates a random number between 1 and 6.
3. It displays the dice result.
4. It checks whether the number is even or odd.
5. It prints the final result.

## Example Output

```text
Rolling the dice...
Dice: 4
Result: Even
```

*Note: The dice result is random and may be different each time the program runs.*

## File
`01-Dice-Roller.py`
----------------------------------------------------------------------------------------------------------
# 02 - Random Number Generator

## Description
This Python program generates random integer and floating-point numbers within a user-defined range.

The user enters a starting number and an ending number, and the program generates two random values.

## Concepts Used
- `import random` – Importing the random module.
- `input()` – Getting input from the user.
- `int()` – Converting input into integers.
- `random.randint()` – Generating a random integer within a specified range.
- `random.uniform()` – Generating a random floating-point number.
- `round()` – Rounding a number to a specified number of decimal places.
- Variables – Storing generated random numbers.
- Comments – Organizing and explaining code sections.

## How It Works
1. The user enters the starting number.
2. The user enters the ending number.
3. The program generates a random integer.
4. The program generates a random floating-point number.
5. The results are stored in variables.
6. Both results are displayed.

## Example Output

```text
Start: 1
End: 10

Integer: 7
Float: 3.5821
```

*Note: The generated numbers may change each time the program runs.*

## File
`02-Random-Number-Generator.py`
-------------------------------------------------------------------------------------------------------

# 03 - Random Math Quiz

## Description
This Python program generates two random numbers and randomly selects a mathematical operation (+, -, or *). The user must calculate the answer, and the program checks whether it is correct.

## Concepts Used
- `random` module
- `random.randint()`
- `random.choice()`
- Lists
- Conditional statements (`if`, `elif`, `else`)
- User input (`input()`)
- Type conversion (`int()`)
- Comparison operators

## How It Works
1. Generates two random integers between 1 and 20.
2. Randomly selects addition, subtraction, or multiplication.
3. Calculates the correct answer.
4. Asks the user to solve the question.
5. Checks the user's answer and displays the result.

## Example Output
```text
What is 8 * 5?
Your answer: 40

Correct!
```

## File
`03-Random-Math-Quiz.py`

--------------------------------------------------------------------------------------------------------

# 04 - Random Math Quiz

## Description
This Python program creates a random math quiz with 5 questions.

It generates random numbers and randomly selects addition, subtraction, or multiplication. The user answers each question, and the program calculates the final score and percentage.

## Concepts Used
- `import random` – Importing the random module.
- `random.randint()` – Generating random integers.
- `random.choice()` – Randomly selecting a mathematical operation.
- Lists – Storing available mathematical operators.
- `for` loop – Repeating the quiz questions.
- `range()` – Controlling the number of iterations.
- `if / elif / else` – Checking mathematical operations and answers.
- `input()` – Getting answers from the user.
- `int()` – Converting user input into an integer.
- `round()` – Rounding the final percentage.
- Variables – Storing scores and calculation results.

## How It Works
1. The program initializes the score and number of questions.
2. It generates two random numbers for each question.
3. It randomly selects an arithmetic operation.
4. The user enters an answer.
5. The program checks whether the answer is correct.
6. The score increases for each correct answer.
7. After all questions, the program calculates the final percentage.
8. The final score and percentage are displayed.

## Example Output

```text
Question 1: What is 8 * 5?
Your answer: 40
Correct!

Question 2: What is 12 + 6?
Your answer: 18
Correct!

----- Result -----
Score: 2 out of 5
Percentage: 40.0%
```

*Note: The questions and results are random and may change each time the program runs.*

## File
`04-Random-Math-Quiz.py`

------------------------------------------------------------------------------------------------------

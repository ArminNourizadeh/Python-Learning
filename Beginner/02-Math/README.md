# 01 - Math Functions Calculator

## Description
This Python program performs several mathematical operations on a number entered by the user.

It calculates the absolute value, rounded number, value rounded to two decimal places, and square root using Python's built-in functions.

## Concepts Used
- `input()` – Getting input from the user.
- `float()` – Converting input into a floating-point number.
- `abs()` – Calculating the absolute value.
- `round()` – Rounding a number to a specified number of decimal places.
- `pow()` – Calculating a number raised to a power.
- Variables – Storing user input and calculation results.
- `print()` – Displaying results.

## Calculations
- Absolute Value – Returns the non-negative value of a number.
- Rounded Number – Rounds the number to the nearest integer.
- Two Decimal Places – Rounds the number to 2 decimal places.
- Square Root – Calculates the square root using `pow(number, 1/2)`.

## How It Works
1. The user enters a number.
2. The program calculates its absolute value.
3. It rounds the number to the nearest integer.
4. It rounds the number to 2 decimal places.
5. It calculates the square root.
6. All results are displayed.

## Example Output

```text
Math Functions Calculator

Enter a number: 25

Results:
Absolute value: 25.0
Rounded number: 25
Two decimal places: 25.0
Square root: 5.0
```

*Note: The square root calculation requires a non-negative number.*

## File
`01-math_functions_calculator.py`

------------------------------------------------------------------------------------------------
# 02 - Number Analyzer

## Description
This Python program analyzes three integers entered by the user.

It finds the largest and smallest numbers, calculates their arithmetic mean, and determines the Greatest Common Divisor (GCD) and Least Common Multiple (LCM).

## Concepts Used
- `import math` – Importing the math module.
- `input()` – Getting input from the user.
- `int()` – Converting input into integers.
- `max()` – Finding the largest number.
- `min()` – Finding the smallest number.
- `round()` – Rounding the average to 2 decimal places.
- `math.gcd()` – Calculating the Greatest Common Divisor.
- `math.lcm()` – Calculating the Least Common Multiple.
- Arithmetic Operators – Performing mathematical calculations.
- Variables – Storing calculation results.

## Calculations
- Largest – Finding the maximum number.
- Smallest – Finding the minimum number.
- Average – Calculating the arithmetic mean.
- GCD – Finding the greatest common divisor.
- LCM – Finding the least common multiple.

## How It Works
1. The user enters three integers.
2. The program finds the largest and smallest numbers.
3. It calculates the arithmetic mean and rounds it to 2 decimal places.
4. It calculates the GCD and LCM using Python's math module.
5. All results are displayed.

## Example Output

```text
Number 1: 12
Number 2: 18
Number 3: 24

Largest: 24
Smallest: 12
Average: 18.0
GCD: 6
LCM: 72
```

## File
`02-number_analyzer.py`

-------------------------------------------------------------------------------------------------------------
### 03. BMI Calculator

A beginner-level Python program that calculates Body Mass Index (BMI) using the user's weight and height.

**Features:**
- Takes weight in kilograms as input.
- Takes height in meters as input.
- Validates weight and height using `while` loops.
- Calculates BMI using the standard formula.
- Rounds the result to two decimal places.
- Displays a BMI category based on adult BMI ranges.

**Mathematical Formula:**

BMI = Weight / (Height × Height)

**Adult BMI Categories:**
- Underweight: BMI < 18.5
- Normal weight: 18.5 ≤ BMI < 25
- Overweight: 25 ≤ BMI < 30
- Obesity: BMI ≥ 30

**Python Concepts Used:**
- `print()`
- `input()`
- Variables
- `float()`
- `while` Loops
- `not` Operator
- Comparison Operators
- Logical Operators
- `if`, `elif`, and `else`
- `round()`
- Arithmetic Operators
- Exponentiation Operator (`**`)

**File:** `03-BMI-Calculator.py`

---

## Project Information

- **Programming Language:** Python
- **Difficulty Level:** Beginner
- **Category:** Health and Utilities

Part of my Python learning journey.

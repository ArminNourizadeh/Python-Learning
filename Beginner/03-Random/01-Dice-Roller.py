import random

print("Rolling the dice...")

dice = random.randint(1, 6)
print("Dice:", dice)

if dice % 2 == 0:
    print("Result: Even")
else:
    print("Result: Odd")

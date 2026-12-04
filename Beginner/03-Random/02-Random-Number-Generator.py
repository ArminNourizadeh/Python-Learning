import random

# Get the range from user
start = int(input("Start: "))
end = int(input("End: "))

# Generate random numbers
random_integer = random.randint(start, end)
random_float = round(random.uniform(start, end), 4)

# Display results
print()
print("Integer:", random_integer)
print("Float:", random_float)

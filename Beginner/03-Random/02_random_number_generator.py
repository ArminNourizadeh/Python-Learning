import random

print("Random Number Generator")
print("-" * 30)

start = int(input("Enter the start of the range: "))
end = int(input("Enter the end of the range: "))

if start > end:
    print("Error: Start cannot be greater than end.")

else:
    random_integer = random.randint(start, end)
    random_float = round(random.uniform(start, end), 4)

    print("\nResults:")
    print("Random integer:", random_integer)
    print("Random decimal number:", random_float)


# Formula 1 Ticket Booking System

print("-" * 35)

# Get the total number of available tickets
total_tickets = int(input("Total tickets available: "))

while not (30000 <= total_tickets <= 200000):
    total_tickets = int(input("Try again, total tickets available: "))

print("-" * 35)

# Get the number of requested tickets
requested_tickets = int(input("How many tickets do you want? "))

while not (1 <= requested_tickets <= total_tickets):
    requested_tickets = int(input("Try again, how many tickets do you want? "))

print("-" * 35)

# Calculate ticket prices
total_price = 0

for i in range(requested_tickets):
    print("Ticket:", i + 1)

    age = int(input("Enter age: "))

    while not (0 <= age <= 120):
        age = int(input("Try again, enter age: "))

    # Determine ticket price based on age
    if 25 < age <= 45:
        price = 250
    elif 18 < age <= 25 or 45 < age <= 60:
        price = 150
    elif 10 < age <= 18 or 60 < age <= 80:
        price = 100
    elif 7 < age <= 10:
        price = 80
    elif 3 < age <= 7:
        price = 50
    else:
        price = 0

    print("Ticket price:", price, "$")
    print("-" * 35)

    total_price += price

# Calculate total price and discount
print("Total price before discount:", total_price, "$")

if total_price >= 750:
    discount = round(total_price * 0.25, 2)
    total_price -= discount

    print("Discount:", discount, "$")

print("Final total price:", round(total_price, 2), "$")
print("-" * 35)

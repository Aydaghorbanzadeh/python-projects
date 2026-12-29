movies = {
    "avatar": 150,
    "titanic": 120,
    "inception": 180
}

total_price = 0

while True:
    print("\n----- Cinema Ticket System -----")
    print("Available movies:")

    for movie, price in movies.items():
        print(movie, ":", price)

    name = input("Enter movie name (or exit): ")

    if name == "exit":
        break

    if name not in movies:
        print("Movie not found")
        continue

    quantity = int(input("Enter number of tickets: "))

    if quantity <= 0:
        print("Invalid quantity")
    else:
        price = movies[name]
        total = price * quantity
        total_price += total

        print("Movie:", name)
        print("Ticket price:", price)
        print("Quantity:", quantity)
        print("Total:", total)

print("\n----- Final Invoice -----")
print("Total price:", total_price)
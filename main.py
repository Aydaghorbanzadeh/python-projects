products = ["bread", "milk", "cheese"]
prices = [30, 50, 80]

shopping_count = 0
total_shopping = 0

while True:
    print("----- Shopping Cart -----")
    print("Available products:", products)

    name = input("Enter name of product: ")

    if name not in products:
        print("Product not found")
    else:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Invalid quantity")
        else:
            index = products.index(name)
            price = prices[index]

            total = price * quantity
            total_shopping += total
            shopping_count += 1

            print("Product:", name)
            print("Price:", price)
            print("Quantity:", quantity)
            print("Total:", total)

    choice = input("Do you want to continue? (y/n): ")

    if choice == "n":
        break

print("----- Final Invoice -----")

print("Total shopping:", total_shopping)
print("Number of purchases:", shopping_count)

if total_shopping > 500:
    print("10% discount")

    discount = total_shopping * 0.10
    final_price = total_shopping - discount

    print("Discount:", discount)
else:
    final_price = total_shopping

print("Final price:", final_price)

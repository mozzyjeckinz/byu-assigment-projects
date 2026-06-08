# Creativity:
# I added a message that tells the user how many items
# are currently in the shopping cart when viewing it.

print("Welcome to the Shopping Cart Program!")

items = []
prices = []

choice = 0

while choice != 5:
    print()
    print("Please select one of the following:")
    print("1. Add item")
    print("2. View cart")
    print("3. Remove item")
    print("4. Compute total")
    print("5. Quit")

    choice = int(input("Please enter an action: "))

    if choice == 1:
        item = input("What item would you like to add? ")
        price = float(input(f"What is the price of '{item}'? "))

        items.append(item)
        prices.append(price)

        print(f"'{item}' has been added to the cart.")

    elif choice == 2:
        print("The contents of the shopping cart are:")

        for i in range(len(items)):
            print(f"{i + 1}. {items[i]} - ${prices[i]:.2f}")

        print(f"\nTotal items: {len(items)}")

    elif choice == 3:
        print("The contents of the shopping cart are:")

        for i in range(len(items)):
            print(f"{i + 1}. {items[i]} - ${prices[i]:.2f}")

        item_number = int(input("Which item would you like to remove? "))

        index = item_number - 1

        if 0 <= index < len(items):
            items.pop(index)
            prices.pop(index)
            print("Item removed.")
        else:
            print("Sorry, that is not a valid item number.")

    elif choice == 4:
        total = 0

        for price in prices:
            total += price

        print(f"The total price of the items in the shopping cart is ${total:.2f}")

    elif choice == 5:
        print("Thank you. Goodbye.")

    else:
        print("Please enter a valid option.")
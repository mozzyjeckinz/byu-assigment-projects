shopping_list = []
print("Please enter the items of the shopping list (type: quit to finish):")
while True:
    item = input("Item: ")
    if item.lower() == "quit":
        break
    shopping_list.append(item)

print("\nThe shopping list is:")
for item in shopping_list:
    print(item)
    print("\nThe shopping list with indexes is:")
for index in range(len(shopping_list)):
    print(f"{index}. {shopping_list[index]}")
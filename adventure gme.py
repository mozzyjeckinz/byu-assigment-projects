print("WELCOME TO THE LOST ISLAND GAME!")
print("You wake up on a beach. You see 3 things in front of you:")
print("SWORD, MAP, or TORCH")

choice1 = input("What do you pick? ").lower()

if choice1 == "sword":
    print("You picked the sword. It feels heavy in your hand.")
    print("You hear something moving in the bushes.")

elif choice1 == "map":
    print("You picked the map. It shows a path into the jungle.")
    print("It looks old and slightly torn.")

elif choice1 == "torch":
    print("You picked the torch. It might help in the dark.")
    print("You notice smoke far away.")

else:
    print("You stand there confused and do nothing.")
print("LOST ISLAND ADVENTURE GAME")
print("You wake up on a strange island with no memory of how you got there.")

print("You see three items on the ground: SWORD, MAP, TORCH")
choice1 = input("Pick one: ").lower()

if choice1 == "sword":
    print("You picked the SWORD. It feels powerful but dangerous.")

    choice2 = input("Do you FIGHT, WAIT, or EXPLORE? ").lower()

    if choice2 == "fight":
        print("You run into the forest and hear a creature!")

        choice3 = input("Do you CONTINUE or RUN? ").lower()

        if choice3 == "continue":
            print("You defeated the creature and found treasure. YOU WIN!")
        elif choice3 == "run":
            print("You escaped but got lost in the jungle.")
        else:
            print("You freeze and nothing happens.")

    elif choice2 == "wait":
        print("You wait and see strange footprints nearby.")

        choice3 = input("Do you FOLLOW or HIDE? ").lower()

        if choice3 == "follow":
            print("You discover a hidden village. YOU WIN!")
        elif choice3 == "hide":
            print("You hide too long and night falls.")
        else:
            print("You hesitate and miss your chance.")

    elif choice2 == "explore":
        print("You explore deeper into the island.")

        choice3 = input("Do you ENTER cave or CLIMB tree? ").lower()

        if choice3 == "enter cave":
            print("A monster appears! You barely escape.")
        elif choice3 == "climb tree":
            print("You spot rescue smoke. YOU WIN!")
        else:
            print("You get confused and stay stuck.")

    else:
        print("Invalid choice. You stand still.")


elif choice1 == "map":
    print("You picked the MAP. It shows a path into the jungle.")

    choice2 = input("Do you FOLLOW path or IGNORE it? ").lower()

    if choice2 == "follow path":
        print("You follow the map and find an old village.")

        choice3 = input("Do you ENTER or OBSERVE? ").lower()

        if choice3 == "enter":
            print("The villagers help you escape. YOU WIN!")
        elif choice3 == "observe":
            print("You are spotted and chased away.")
        else:
            print("You hesitate and lose time.")

    elif choice2 == "ignore it":
        print("You ignore the map and get lost.")

        choice3 = input("Do you CLIMB tree or WALK? ").lower()

        if choice3 == "climb tree":
            print("You see rescue signals. YOU WIN!")
        elif choice3 == "walk":
            print("You wander forever in the jungle.")
        else:
            print("You sit down and wait.")

    else:
        print("You tear the map and do nothing.")


elif choice1 == "torch":
    print("You picked the TORCH. You see smoke in the distance.")

    choice2 = input("Do you FOLLOW SMOKE, ENTER CAVE, or STAY? ").lower()
    if choice2 == "follow smoke":
        print("You find a rescue team. YOU WIN!")

    elif choice2 == "enter cave":
        print("You enter a dark cave with strange sounds.")

        choice3 = input("Do you RUN or EXPLORE? ").lower()

        if choice3 == "run":
            print("You escape safely.")
        elif choice3 == "explore":
            print("You find treasure but get trapped.")
        else:
            print("You stand still and hear noises.")

    elif choice2 == "stay":
        print("You stay on the beach as night falls.")

        choice3 = input("Do you SLEEP or WALK? ").lower()

        if choice3 == "sleep":
            print("A rescue boat finds you. YOU WIN!")
        elif choice3 == "walk":
            print("You get lost in the dark.")
        else:
            print("You sit until morning.")

    else:
        print("You waste time and nothing happens.")

else:
    print("Invalid choice. You stay confused on the island.")
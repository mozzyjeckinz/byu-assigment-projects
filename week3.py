animal = input("what is your favourite animal?")
animal_lc = animal.lower()
sound = ""

if animal_lc == "cat":
    sound = "meow"
elif animal_lc == "dog":
    sound = "ruff"
else:
    sound = "unknown"

    print(f"the {animal} makes the sound: {sound}.")


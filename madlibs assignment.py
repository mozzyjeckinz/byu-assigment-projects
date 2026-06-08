print("please enter the following:")

adjective = input("adjective: ")
animal = input("animal: ")
verb = input("verb: ")
exclamation = input("exclamation: ")
verb2 = input("verb: ")
verb3 = input("verb: ")

print("\nYour story is:\n")

story = f"""
The other day, I was really in trouble. It all started when I saw a very
{adjective} {animal} {verb} down the hallway. "{exclamation.capitalize()}!"
I yelled. But all I could think to do was to {verb2} over and over.
Miraculously, that caused it to stop, but not before it tried to {verb3}
right in front of my family.
"""

print(story)

friend = []
friend.append("Alice")
friend.append("Bob")
friend.append("Charlie")
new_friend = input("Enter a new friend's name: ")
friend.append(new_friend)
for friend in friend:
    print(friend)
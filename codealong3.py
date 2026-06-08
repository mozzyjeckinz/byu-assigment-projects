score = int(input("what score did you get?: "))
print(f"taking the curve into account you got a: {score + 10}!")

grade = ""
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"
    
print(f"you got a {grade} overall grade.")
if (score >= 70):
    print("congrats you passed!")
else:    print("sorry you failed, better luck next time!")

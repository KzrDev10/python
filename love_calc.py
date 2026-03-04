print("Welcome to lovs calculator")

your_name = input("What is your name? \n")
their_name = input("What is their name? \n")

combined_name = your_name + their_name

combined_name = combined_name.lower()

t = combined_name.count("t")
r = combined_name.count("r")
u = combined_name.count("u")
e = combined_name.count("e")

true = t + r + u + e

l = combined_name.count("l")
o = combined_name.count("o")
v = combined_name.count("v")
e = combined_name.count("e")

love = l + o + v + e

scoree = str(true) + str(love)

print(f"Your love score is {scoree}%")

if int((scoree)) < 10 or int((scoree)) > 90:
    print(f"Your score is {scoree} you go together like coke and mentos")
elif int((scoree)) >= 40 and int((scoree)) <= 50:
    print(f"Your score is {scoree} you are alright together")
else:
    print(f"Your score is {scoree}")
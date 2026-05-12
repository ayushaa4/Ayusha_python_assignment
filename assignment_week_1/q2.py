name = input("Enter your full name: ")

names = name.split()

first_initial = names[0][0]
last_initial = names[1][0]

print(f"Your initials are: {first_initial.upper()}.{last_initial.upper()}")

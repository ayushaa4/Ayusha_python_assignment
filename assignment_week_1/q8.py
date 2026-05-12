password = input("Enter the password: ")

length = len(password)

letter = False
number = False
special = False

for ch in password:
    if ch.isalpha():
        letter = True
    elif ch.isdigit():
        number = True
    elif ch in "@#$%&":
        special = True

if length < 6 or (letter and not number):
    print("Weak")

elif length >= 8 and letter and number and special:
    print("Strong")
    
elif length >= 6 and letter and number:
    print("Moderate")

else:
    print("Weak")
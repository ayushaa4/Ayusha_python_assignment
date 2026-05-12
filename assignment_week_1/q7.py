numbers = input("Enter list of numbers: ").split()

for num in numbers:
    
    num = int(num)

    if num > 50:
        break

    if num % 5 == 0:
        continue

    print(num)
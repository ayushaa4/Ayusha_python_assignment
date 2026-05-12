email = input("Enter an email address: ")
position = email.index("@")

domain = email[position + 1:]
print("Domain:", domain)
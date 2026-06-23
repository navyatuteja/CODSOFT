import random
import string

print("===== PASSWORD GENERATOR =====")
print("Create a secure password of your choice\n")

password_length = int(input("Enter the password length: "))

include_symbols = input("Do you want special characters? (yes/no): ").lower()

characters = string.ascii_letters + string.digits

if include_symbols == "yes":
    characters += string.punctuation

final_password = ""

for i in range(password_length):
    random_character = random.choice(characters)
    final_password += random_character

print("\nYour generated password is:")
print(final_password)

if password_length >= 12:
    print("Password Strength: Strong")
elif password_length >= 8:
    print("Password Strength: Medium")
else:
    print("Password Strength: Weak")
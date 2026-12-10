import string
import random

lowercase_letters = list(string.ascii_lowercase)
uppercase_letters = list(string.ascii_uppercase)
digits = list(string.digits)
symbols = list(string.punctuation)

while True:
    try:
        length = int(input("How many characters do you want your password to be? (5-35): "))
        if length < 5:
            print("Minimum 5 characters required.")
        elif length > 35:
            print("Maximum 35 characters allowed.")
        else:
            break
    except ValueError:
        print("Please enter a valid number.")

random.shuffle(lowercase_letters)
random.shuffle(uppercase_letters)
random.shuffle(digits)
random.shuffle(symbols)

password = []

password.append(random.choice(lowercase_letters))
password.append(random.choice(uppercase_letters))
password.append(random.choice(digits))
password.append(random.choice(symbols))

all_chars = lowercase_letters + uppercase_letters + digits + symbols
random.shuffle(all_chars)

for i in range(length - 4):
    password.append(random.choice(all_chars))

random.shuffle(password)
generated_password = "".join(password)
print(f"Generated Password: {generated_password}")

with open("passwords.txt", "a", encoding="utf-8") as f:
    f.write(generated_password + "\n")
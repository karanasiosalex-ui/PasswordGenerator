import random
import sys
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']


print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password?\n"))

if nr_letters > 10:
    print("This number is invalid")
    sys.exit()

password_1 = ""
for char in range(nr_letters):
     password_1 += random.choice(letters)
print(password_1)

nr_symbols = int(input(f"How many symbols would you like?\n"))
if nr_symbols > 10:
    print("This number is invalid")
    sys.exit()

password_2 = ""
for char in range(nr_symbols):
    password_2 += random.choice(symbols)
print(password_2)


nr_numbers = int(input(f"How many numbers would you like?\n"))
if nr_numbers > 10:
    print("This number is invalid")
    sys.exit()

password_3 = ""
for char in range(nr_numbers):
    password_3 += random.choice(numbers)
print(password_3)

total_password = [password_1, password_2, password_3]
random.shuffle(total_password)

final_password = ""
for char in total_password:
    final_password += char
print(f"Your final password is {final_password}")
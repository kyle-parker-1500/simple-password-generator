import random

print('Password Generator: ')

chars = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ!@#$%^&*()?0123456789'

number = input("How many passwords? ")
number = int(number)

length = input("Length of passwords: ")
length = int(length)

print("Here are your passwords:")

for i in range(number):
    passwords = ''
    for j in range(length):
        passwords += random.choice(chars)
    print(passwords)

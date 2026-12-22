letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n',
           'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D',
           'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S',
           'T', 'U', 'V', 'W', 'X', 'Y', 'Z']

numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']

symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']
import random
print("WELCOME TO PASSWORD GENERATOR")
l= int(input("How many letters you want "))
n=int(input("How many numbers you want "))
s=int(input("How many symbols you want "))
password = []
for i in range (l):
    char = random.choice(letters)
    password += char
#print(password)
for i in range (n):
    random.choice(numbers)
    password += random.choice(numbers)
#print (password)
for i in range (s):
    random.shuffle(symbols)
    password += random.choice(symbols)
#print (password)
random.shuffle(password)
#print (password)
passw = ""
for i in password:
    passw += i
print ("Your Password is:")
print(passw)
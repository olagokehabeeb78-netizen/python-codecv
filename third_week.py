# import math as mth
# from math import sqrt
# import datetime
# import json

# print(mth.trunc(22000.6758904949))
# print(mth.sqrt(25))
# print(sqrt(4))
# print(datetime.datetime.now())
# print(datetime.datetime(2025,9, 29))

# student = {
#     "namem":"Ade",
#     "school":"OIC", 
#     "age": 12,
#     "complexion": "dark"
# }
# x = '{"name":"john", "age": 30, "city" :"new york"}'

# ans = json.dumps(student, indent=4)
# res = json.loads(x)
# print(type(student))
# print((x))
# print(res)
# print(type(res))

# print(ans)
# print(type(ans))

# file = open("demo.txt", "r")
# print(file.read())
# append_file = open("demo.txt", "a")
# print(append_file.write("The name of my friend is ola."))
# write_file = open("demofile.txt", "w")
# write_file("1234567890")
# write_file.close()
# import os
# import random

# sol = random.randint(0, 20)
# guess_number = 12
# if (sol == guess_number):
#     print("You win")
# else:
#     print("You won, you are part of the best gabblers!")
# print(sol)    

# with open("demo.txt", "w") as f:
#     print(f.read("i am 12"))
    # print(f.read())

# with open("demofile.txt", "x") as new_file:
#     print(new_file)
# if os.path.exists("demofile.txt"):
#     os.remove("demofile.txt")
# else:
#     print("Dosen't exist")    

# error handling
# try:
#     with open("demo.txt", "r") as file:
#         content = file.read()
# except FileNotFoundError:
#     print("This file doesn't exist.")
# except NameError:
#     print("Name dosen't exist")
# finally:
#  print("An error occur")
    # if file:
    #     print(content)                



# num = int(input("Enter a number: "))
# try:
#     def multiplication_table():
#         for n in range(1, 13):
#             if (num >= 1):
#                 print(f"{num} x {n} = {num * n}")
#         else:
#             print("You can't check the multiple of zero and negative integer")
#     multiplication_table()
# except ValueError:
#     print("Ensure you enter a number.")              

# import random
# attempt = 0
# while True :
#     user_guess_number = []
#     for m in range(2):
#         y = int(input(f'enter a number{m+1}:'))
#         user_guess_number.append(y)
#         computer_number = []
#         attempt+=1
#         for n in range (2):
#             comp = random.randint(0,20)
#             computer_number.append(comp)
#             print("user number:",user_guess_number)

# simple banking transaction log
log_file = "transactions.txt"
def log_file_transaction(action, amount, balance):
    with open(log_file,"a") as f:
        f.write(f"{datetime.datetime.now()} | {action} | Amount:{amount} | balance:{balance}\n")

def deposit(amount):
    global balance
    balance = amount
    log_transaction("Deposit", amount, balance: {balance}) 
    print(f"Deposited (amount). New balance:{balance}")

def withdrawal(amount):
    global balance
    if amount > balance:
        print("insufficient funds")
    else:
        balance = amount
        log_transaction("withdraw", amount, balance)
        print(f"withdraw {amount}. New balance: {balance}")    

def check_balance():
    print(f"Your balance is: {balance}")


print("welcome to simple banking system")
print("Your account number is:"account_number)

while True:
    print("\n1. Deposit\n2. Withdraw\n3. check balance\n4. Exit") 
    choice = input("Enter choice: ")

if choice == "1":
    amt = float(input("Enter deposit amount: "))
    deposit(amt)
elif choice == "2":
    amt = float(input("Enter withdraw amount: "))
    withdraw(amt)
elif choice == "3":
    check_balance()
elif choice == "4":
    print("Thank you for banking with us.")
    break 
else:
    print("Invalid choice. Try again.")                                   
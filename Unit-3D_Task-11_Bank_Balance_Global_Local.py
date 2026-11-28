# Program to demonstrate global and local bank balance variables

balance = 100

def deposit(amount):
    global balance
    balance = balance + amount

def show_local_balance():
    balance = 50
    print("Local balance:", balance)

deposit(20)
show_local_balance()
print("Account balance:", balance)

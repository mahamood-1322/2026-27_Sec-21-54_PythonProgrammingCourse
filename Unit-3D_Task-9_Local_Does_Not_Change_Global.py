# Program to show that a local variable does not change a global variable

number = 1

def show_number():
    number = 2
    print("Local number:", number)

show_number()
print("Global number:", number)

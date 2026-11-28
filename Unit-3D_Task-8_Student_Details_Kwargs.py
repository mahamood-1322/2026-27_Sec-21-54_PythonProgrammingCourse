# Program to display student name and subject marks using keyword arguments

def student_details(**details):
    for key, value in details.items():
        print(key, ":", value)

student_details(name="Ali", Java=85, Math=90, Science=80)

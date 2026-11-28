# Program to remove duplicate elements from a list

numbers = [1, 2, 1, 3, 2, 4]
unique_numbers = []

for number in numbers:
    if number not in unique_numbers:
        unique_numbers.append(number)

print("Original list:", numbers)
print("List without duplicates:", unique_numbers)

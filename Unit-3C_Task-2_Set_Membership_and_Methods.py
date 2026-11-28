# Program to demonstrate set membership testing and methods

numbers = {1, 2, 3}

print("Original set:", numbers)
print("Is 20 present?", 2 in numbers)

numbers.add(4)
print("After add:", numbers)

numbers.remove(2)
print("After remove:", numbers)

numbers.discard(5)
print("After discard:", numbers)

'''
Question
By using list comprehension, please write a program to print the list after removing
the value 24 in [12,24,35,24,88,120,155].

Hints
Use list's remove method to delete a value.
'''
numbers = [12,24,35,24,88,120,155]

array = [value for i, value in enumerate(numbers) if value != 24]
print(array)
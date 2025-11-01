'''
Question
By using list comprehension, please write a program to print the list after
 removing the 2nd - 4th numbers in [12,24,35,70,88,120,155].

Hints
Use list comprehension to delete a bunch of element from a list. Use enumerate() to get (index, value) tuple.
'''
numbers = [12,24,35,70,88,120,155]

indices = [2,4]
new_array = []
for index, value in enumerate(numbers):
    if index <3 or index > 4:
        new_array.append(value)
print(new_array)
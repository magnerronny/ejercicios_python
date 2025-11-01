'''
Question:
Define a function which can generate and print a list where the values are square of numbers between 1 and 20
(both included).

Hints:
Use ** operator to get power of a number.Use range() for loops.Use list.append() to add values into a list.
'''

def lista():
    return [i**2 for i in range(0,21)]

print(lista())
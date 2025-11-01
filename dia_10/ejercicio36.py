'''
Question:
Define a function which can generate a list where the values are square of numbers between 1 and 20 (both included).
Then the function needs to print all values except the first 5 elements in the list.

Hints: Use ** operator to get power of a number.
Use range() for loops.Use list.append() to add values into a list.Use [n1:n2] to slice a list
'''
def generate(n):
    lista = [i**2 for i in range(0,n+1)]
    print(lista[5:])

generate(20)
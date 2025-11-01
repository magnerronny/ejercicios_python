'''
Question:
Write a program which can map() to make a list whose elements are square of numbers between 1 and 20 (both included).

Hints:
Use map() to generate a list. Use lambda to define anonymous functions.

'''

numbers = list(map(lambda x: x*2, [n for n in range(0,21)]))
print(numbers)

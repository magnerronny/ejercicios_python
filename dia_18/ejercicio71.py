'''
Question
Please write a program to output a random number, which is divisible by 5 and 7, 
between 10 and 150 inclusive using random module and list comprehension.

Hints
Use random.choice() to a random element from a list.
'''
import random

data = [x for x in range(10,150) if x%2==0 and x%7==0]
result = random.choice(data)
print(result)
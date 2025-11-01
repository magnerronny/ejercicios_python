'''
Question
Please write a program to print the running time of execution of "1+1" for 100 times.

Hints
Use timeit() function to measure the running time.
'''
import datetime

before = datetime.datetime.now()
suma=0
for i in range(100):
    x = 1+1
after = datetime.datetime.now()

result = after - before
print(result.microseconds)
'''Write a program which can compute the factorial of a given numbers.The results should be printed in a 
comma-separated sequence on a single line.Suppose the following input is supplied to the program: 8 Then, 
the output should be:40320 '''

from functools import reduce

number = int(input("enter your number: "))
result = 1
for i in range(1,number+1):
    result *= i

print(result)

# ===============================



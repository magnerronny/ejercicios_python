'''
Question 12
Question:
Write a program, which will find all such numbers between 1000 and 3000 (both included) such that each digit
of the number is an even number.The numbers obtained should be printed in a comma-separated sequence on a single line.

Hints:
In case of input data being supplied to the question, it should be assumed to be a console input.
'''

result  = []
for value in range(1000, 3000):
    sum = 0
    for valor in str(value):
        if int(valor) % 2 == 0:
            sum += 1
            if sum == len(str(value)):
                result.append(value)
print(result)

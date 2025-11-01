'''
Question
Please write a program which accepts basic mathematic expression from console and print the evaluation result.

Example: If the following n is given as input to the program:

35 + 3
Then, the output of the program should be:

38
'''
s = input('enter a message: ')
data = s.split(' ')
result = eval(f"{data[0]} {data[1]} {data[2]}")
print(result)
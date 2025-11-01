'''
Write a program which accepts a sequence of comma-separated numbers from console
and generate a list and a tuple which contains every number.Suppose the following
input is supplied to the program:
'''
number = input("enter a number whit comma: ")

lista = number.split(',')

tupla = tuple(lista)

print(f"la lista es {lista}")
print(f"la tupla es {tupla}")
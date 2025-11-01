'''
With a given integral number n, write a program to generate a dictionary that contains (i, i x i) 
such that is an integral number between 1 and n (both included).
and then the program should print the dictionary.Suppose the following input is supplied to the program: 8
Then, the output should be:
'''

number =  int(input("enter your number: "))

diccionario = {}
indice = 1
while indice <= number:
    diccionario[indice] = indice * indice
    indice = indice + 1

print(diccionario)
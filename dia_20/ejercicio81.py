'''
Question
By using list comprehension, please write a program to print the list after removing numbers which are divisible
by 5 and 7 in [12,24,35,70,88,120,155].
Hints
Use list comprehension to delete a bunch of element from a list.
'''

numeros = [12,24,35,70,88,120,155]

new_list = []

for i in numeros:
    if i % 35 != 0:
        new_list.append(i)

print(new_list)
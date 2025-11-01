'''
Question
Please write a program which accepts a string from console and print it in reverse order.
Example: If the following string is given as input to the program:*
rise to vote sir
Then, the output of the program should be:
ris etov ot esir
'''
texto = 'rise to vote sir'

new_texto = ''

leng = len(texto)
while  leng > 0:
    new_texto += texto[leng-1]
    leng -= 1

print(new_texto)
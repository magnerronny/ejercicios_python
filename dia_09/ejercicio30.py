'''
Question:
Define a function that can accept two strings as input and print the string with maximum length in console.
If two strings have the same length, then the function should print all strings line by line.
Hints:
Use len() function to get the length of a string.
'''
def strings(n1,n2):
    n1_len = len(n1)
    n2_len = len(n2)
    if n1_len > n2_len:
        print(f'the string {n1} have max len {n1_len}')
    elif n2_len > n1_len:
        print(f'the string {n2} have max len {n2_len}')
    else:
        print(n1)
        print(n2)

strings("puerco",'puerco')
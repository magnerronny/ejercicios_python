'''
Question
Please write a program which count and print the numbers of each character in a string input by console.

Example: If the following string is given as input to the program:

abcdefgabc
Then, the output of the program should be:
'''

s = 'abcdefgabc'
for i in sorted(set(s)):
    print(f'{i}, {s.count(i)}')
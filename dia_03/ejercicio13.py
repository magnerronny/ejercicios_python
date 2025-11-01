'''
Question 13
Question:
Write a program that accepts a sentence and calculate the number of letters and digits.
Suppose the following input is supplied to the program:
hello world! 123
Then, the output should be:
LETTERS 10
DIGITS 3
'''
texto = input("enter a text: ")

letters = []
digits = []

print(type(4))

for value in texto:
    if value.isdigit():
        digits.append(value)
    elif isinstance(value, str) and value != ' ' and value != '!':
        letters.append(value)

print(f"{len(letters)}")
print(f"{len(digits)}")

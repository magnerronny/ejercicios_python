'''
Question 14
Question:
Write a program that accepts a sentence and calculate the number of upper case letters and lower case letters.
Suppose the following input is supplied to the program:
Hello world!
Then, the output should be:
UPPER CASE 1
LOWER CASE 9
Hints:
In case of input data being supplied to the question, it should be assumed to be a console input.
'''
upper = []
lower = []
text = input("enter a number: ")
for value in text:
    if value.isalpha() and value == value.upper():
        upper.append(value)
    elif value.isalpha() and value == value.lower():
        lower.append(value)
print(f"upper case: {len(upper)}")
print(f"lower case: {len(lower)}")

'''
Question
Write a function to compute 5/0 and use try/except to catch the exceptions.

Hints
Use try/except to catch exceptions.

'''

def compute(n):
    try:
        n/0 == 5/0
    except:
        print (f'error')

compute(5)
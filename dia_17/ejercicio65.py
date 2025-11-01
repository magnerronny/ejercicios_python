'''
Question
Please write assert statements to verify that every number in the list [2,4,6,8] is even.

Hints
Use "assert expression" to make assertion.
'''

def par(list):
    for i in list:
        if i % 2 != 0:
            return False
    return True

print(par([2,4,6,8]))
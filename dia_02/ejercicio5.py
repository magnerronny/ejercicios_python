'''
Question:
Define a class which has at least two methods:

getString: to get a string from console input
printString: to print the string in upper case.
Also please include simple test function to test the class methods.

Hints:
Use init method to construct some parameters
'''

class InputOutOutput:
    def __init__(self, value=''):
        self.value = value

    def getString (self, new_value):
        self.value = new_value

    def printString (self):
        print(f"{self.value.upper()}")

intputoutput = InputOutOutput()
intputoutput.getString('valores_modernos')
intputoutput.printString()
'''
Question
Define a class Person and its two child classes: Male and Female.
All classes have a method "getGender" which can print "Male" for Male class and "Female" for Female class.
Hints
Use Subclass(Parentclass) to define a child class.
'''
class Person:
    def getGender(self):
        print('unknow')

class Male(Person):
    def getGender(self):
        print('Male')

class Female(Person):
    def getGender(self):
        print('Female')

aMale = Male()
aFemale= Female()
aMale.getGender()
aFemale.getGender()
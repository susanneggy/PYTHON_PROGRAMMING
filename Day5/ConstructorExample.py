#Default Constructor
class Student:
    batch=4 #Data
    def __init__(self,name):    #method
        self.name=name
        print(self.name)
#Create instance or object of class
s1=Student("Susanne")
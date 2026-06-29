# print(10+20)
# print("Hello"+"Guys")

#Custom Operator Overloading:
class Book:
#     def __init__(self,pages):
#         self.pages=pages
#Magic Method:
    def _add(self,other):
        return self.pages+other.pages
b1=Book(100)
b2=Book(300)
print(b1+b2)
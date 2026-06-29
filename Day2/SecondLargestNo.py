a=int(input("Enter value of a"))
b=int(input("Enter value of b"))
c=int(input("Enter value of c"))
if a>=b and a<=c or a<=b and a>=c:
    print(a)
elif b>=a and b<=c or b<=a and b>=c:
    print(b)
else:
    print(c)
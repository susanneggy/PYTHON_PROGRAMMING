a=int(input("Enter value of a:"))
b=int(input("Enter value of b:"))
c=int(input("Enter value of c:"))
d=int(input("Enter value of d:"))
if a>=b and a>=c and a>=d:
    print(a)
if b>=c and b>=d:
    print(b)
elif c>=d:
    print(c)
else:
    print(d)


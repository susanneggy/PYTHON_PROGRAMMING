#Keprekar Number
n=int(input("Enter value of n:"))
square=n*n
digits=(len(str(n)))
right=square%(10**digits)
left=square//(10**digits)
if left+right==n:
    print("Keprekar number")
else:
    print("Not keprekar number")

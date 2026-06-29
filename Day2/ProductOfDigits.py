n=int(input("Enter number:"))
product=1
while n>0:
    ld=n%10
    n=n//10
    product=ld*product
print("Product is:",product)

#Electricity Bill Calculator
#1st 100 units=1.50/unit
#Next 100 units=2.50/unit
#More than 200 units=4/units
#calculate bill
N=int(input("Enter value of units"))
if (N<=100 and N>0):
    result=1.50*N
elif(N<=200):
    result=(1.50*N)+((N-100)*2.5)
else:
    result=(1.50*N)+(2.50*N)+((N-200)*4)
print(result)


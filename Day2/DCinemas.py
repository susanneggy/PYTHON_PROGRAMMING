tickets=int(input("Enter number of tickets"))
price=float(input("enter price:"))
category=int(input("Enter 1 or 0"))
discount=0
amount=0
#Edge cases or input constraints
if tickets>15:
    discount+=20
if category==1:
    discount+=5
if discount>0:
    amount=amount-(amount*discount/100)
    if tickets>15 and category==1:
        print("Discount applied-1.Maxticket and 2.Student")
    elif tickets>15:
        print("Maximum discount applied")
    else:
        print("Student Discount applied")
else:
    print("no discount")
    print("Total amount:",amount)




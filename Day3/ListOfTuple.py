tuple_list=eval(input("Enter column index k:"))
k=int(input("Enter column index k:"))
product=0
for tup in tuple_list:
    product=product*tup[k]
print(f"Product of values:{k}:(product)")
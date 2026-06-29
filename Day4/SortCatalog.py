products=eval(input("Enter dictionary:"))
choice=input("Key/Price")
def get_value(item):
    return item[1]
if choice=="Key":
    sorted_dic=dict(sorted(products.items()))
    print("Sorted Dictionary:",sorted_dic)
elif choice=="Price":
    sorted_dic=dict(sorted(products.items(),key=get_value))
    print("Sorted Dictionary:",sorted_dic)
else:
    print("Invalid Choice")


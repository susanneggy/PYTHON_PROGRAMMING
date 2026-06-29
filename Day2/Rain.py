amount=int(input("Enter amount of rain(in mm):"))
if 0<amount<1:
    print("No Rain")
if 1<amount<5:
    print("Light Rain")
elif 5<amount<10:
    print("Moderate Rain")
else:
    print("Heavy Rain")

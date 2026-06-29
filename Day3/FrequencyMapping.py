numbers=list(map(int,input("Enter list:").split()))
k=int(input("Enter threshold value k:"))
count=0
freq=dict()
for num in numbers:
    freq[num]=freq.get(num,0)+1
for num,count in freq.items():
    if count>k:
        print(f"{num}:{count} times")    
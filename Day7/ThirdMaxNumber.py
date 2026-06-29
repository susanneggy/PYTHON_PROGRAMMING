def ThirdMax(nums):
    unique=set(nums)
    unique=sorted(unique,reverse=True)
    #Return 3rd element:[1,2,3]...1
    if len(unique)>=3:
        return unique[2]
    else:
        unique[0]
n=int(input("Enter n:"))
nums=list(map(int,input("Enter numbers:").split()))
print(ThirdMax(nums))

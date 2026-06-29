#[1,3,5,7,9] renewal in atmost 4 days....k=4
#max-min<=4
#Sliding Window
def longestWindow(nums,k):
    left=0
    maxlen=0
    for right in range(len(nums)):
        while nums[right]-nums[left]>k:
            left+=1
            maxlen=max(maxlen,right-left+1)
    return maxlen
#Driver Code
nums=[1,3,5,7,9]
k=4
print(longestWindow(nums,k))
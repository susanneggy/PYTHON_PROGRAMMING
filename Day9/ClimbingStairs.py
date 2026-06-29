n=4            #5
#DP starts from 0...so n=4
dp=[0]*(n+1)
dp[0]=1
dp[1]=1
for i in range(2,n+1):
    dp[i]=dp[i-1]+dp[1-2]
print(dp[n])
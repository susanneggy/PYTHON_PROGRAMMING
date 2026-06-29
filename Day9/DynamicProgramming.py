s = "226"

n = len(s)

dp = [0] * (n + 1)

# Initialization
dp[0] = 1
dp[1] = 1

for i in range(2, n + 1):

    # Single digit
    one_digit = int(s[i-1])

    if 1 <= one_digit <= 9:
        dp[i] += dp[i-1]

    # Two digits
    two_digit = int(s[i-2:i])

    if 10 <= two_digit <= 26:
        dp[i] += dp[i-2]

print(dp[n])
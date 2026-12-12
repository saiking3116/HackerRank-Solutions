# Enter your code here. Read input from STDIN. 
Print output to STDOUT
n = int(input())
a = list(map(int, input().split()))
k = int(input())

for i in range(0, n, k):
    a[i:i+k] = a[i:i+k][::-1]

print(*a)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna
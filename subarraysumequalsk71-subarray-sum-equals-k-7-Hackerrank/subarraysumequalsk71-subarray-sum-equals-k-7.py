n = int(input())
a = list(map(int, input().split()))
k = int(input())

c = 0

for i in range(n):
    s = 0

    for j in range(i, n):
        s = s + a[j]

        if s == k:
            c = c + 1

print("The count of the subarray whereas equals to 
the target is :", c)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna
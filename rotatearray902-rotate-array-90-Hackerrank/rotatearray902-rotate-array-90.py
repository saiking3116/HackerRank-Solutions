n = int(input())
a = list(map(int, input().split()))
k = int(input())

k = k % n

b = a[-k:] + a[:-k]

print(*b)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna
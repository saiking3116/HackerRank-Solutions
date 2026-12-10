import math

n = int(input().strip())
m = int(input().strip())
a = list(map(int, input().split()))

print(math.ceil(sum(a) / m))

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna
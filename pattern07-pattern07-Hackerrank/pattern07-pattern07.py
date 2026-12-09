n = int(input().strip())
for k in range(1, n + 1):
    spaces = " " * (n - k)
    stars = "*" * k
    print(spaces + stars)
for k in range(n - 1, 0, -1):
    spaces = " " * (n - k)
    stars = "*" * k
    print(spaces + stars)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna
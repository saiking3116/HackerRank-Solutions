# Enter your code here. Read input from STDIN. Print output to STDOUT
n = int(input())
arr = []
for _ in range(n):
    arr.append(int(input()))
max_val = arr[0]
for x in arr[1:]:
    if x > max_val:
        max_val = x
print(f"Max={max_val}")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna
import sys

data = sys.stdin.read().split()

if len(data) >= 2:
    rows = int(data[0])
    cols = int(data[1])
    nums = list(map(int, data[2 : 2 + rows * 
    cols]))

    total = 0
    for i in range(rows):
        for j in range(cols):
            if i == 0 or i == rows - 1 or (i + j 
            == cols - 1):
                total += nums[i * cols + j]

    print(f"Sum of Zig-Zag pattern is {total}")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna
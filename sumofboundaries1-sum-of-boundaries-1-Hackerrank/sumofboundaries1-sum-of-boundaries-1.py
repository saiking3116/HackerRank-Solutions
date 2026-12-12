# Enter your code here. Read input from STDIN. 
Print output to STDOUT
import sys

tokens = sys.stdin.read().split()

if len(tokens) >= 2:
    rows = int(tokens[0])
    cols = int(tokens[1])
    vals = list(map(int, tokens[2 : 2 + rows * 
    cols]))

    boundary_sum = 0
    for i in range(rows):
        for j in range(cols):
            if i == 0 or i == rows - 1 or j == 0 
            or j == cols - 1:
                boundary_sum += vals[i * cols + j]

    print(f"Sum of boundary is {boundary_sum}")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna
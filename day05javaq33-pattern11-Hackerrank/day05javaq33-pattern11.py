# Enter your code here. Read input from STDIN. Print output to STDOUT
n = int(input().strip())
code = ord("A")

for row_len in range(1, n + 1):
    letters = []
    for _ in range(row_len):
        letters.append(chr(code))
        code += 1
    print(" ".join(letters))

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna
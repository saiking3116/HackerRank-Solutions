# Enter your code here. Read input from STDIN. Print 
output to STDOUT
word = input()
total = 0

for i in range(len(word) - 1):
    first = ord(word[i])
    second = ord(word[i + 1])
    total += abs(first - second)

print(total)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna
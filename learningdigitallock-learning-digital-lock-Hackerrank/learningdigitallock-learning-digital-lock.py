n = int(input())
b = bin(n)[2:]
r = ""
for i in b:
    if i == "0":
        r += "1"
    else:
        r += "0"
print(int(r, 2))

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna
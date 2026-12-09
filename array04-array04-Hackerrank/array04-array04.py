n = int(input())
ns = list(map(int, input().split()))[:n]
mx = -1
for x in ns:
    if 10 <= x <= 99 and x > mx:
        mx = x
if mx != -1:
    print(f"The rose he chose from the box is {mx}")
else:
    print("Roses are not Found")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna
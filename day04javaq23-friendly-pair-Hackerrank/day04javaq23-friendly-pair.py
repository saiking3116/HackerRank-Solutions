a = int(input())
b = int(input())
s1 = 0
s2 = 0
for i in range(1, a + 1):
    if a % i == 0:
        s1 = s1+i
for i in range(1, b + 1):
    if b % i == 0:
        s2 =s2+ i
if (s1//a) == (s2//b):
    print("The Given Number", a, "and", b, "are Friendly Pairs.")
else:
    print("The Given Number", a, "and", b, "are Not Friendly Pairs.")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna
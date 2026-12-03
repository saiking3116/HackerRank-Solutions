a = int(input())
b = int(input())

e = 0
o = 0

if a <= 1 or a >= 100 or b <= 1 or b >= 100:
    print("Invalid Input")
else:
    for i in range(a, b+1):
        if i % 2 == 0:
            e = e + i
        else:
            o = o + i

    print("The Even Sum value is %.2f" % e)
    print("The Odd Sum value is %.2f" % o)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna
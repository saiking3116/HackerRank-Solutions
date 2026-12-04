nums = open(0).read().split()
liters = float(nums[0])
distance = float(nums[1])

if liters <= 0 or distance <= 0:
    print("Invalid Input")
else:
    l_per_100 = (liters / distance) * 100
    miles = distance * 0.6214
    gallons = liters * 0.2642
    mpg = miles / gallons

    print("Liters/100KM")
    print("%.2f" % l_per_100)
    print("Miles/gallons")
    print("%.2f" % mpg)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna
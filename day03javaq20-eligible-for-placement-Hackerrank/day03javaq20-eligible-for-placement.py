name = input()
arrears = int(input())
cpga = int(input())

print("Name of the Student:" + name)

if arrears == 1 and cpga > 70:
    print(name + " is Eligible for Placement")
elif (arrears == 1 or arrears == 2) and cpga > 75:
    print(name + " is Eligible for Placement")
else:
    print(name + " is Not Eligible for Placement")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna
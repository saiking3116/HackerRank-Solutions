import sys

data = sys.stdin.read().split()
name = data[0]
arrears = int(data[1])
cpga = int(data[2])

print(f"Name of the Student:{name}")
if (arrears == 1 and cpga > 70) or ((arrears == 1 or 
arrears == 2) and cpga > 75):
    print(f"{name} is Eligible for Placement")
else:
    print(f"{name} is Not Eligible for Placement")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna
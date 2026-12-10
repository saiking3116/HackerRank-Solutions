n = int(input())
ages = list(map(int, input().split()))

if n < 0 or any(age < 0 for age in ages):
    print("Invalid Input")
else:
    print(f"Youngest={min(ages)}")
    print(f"Oldest={max(ages)}")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna
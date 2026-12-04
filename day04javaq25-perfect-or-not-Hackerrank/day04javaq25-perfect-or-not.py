# Enter your code here. Read input from STDIN. Print output to STDOUT
n = int(input())
if n < 0:
    print("Invalid Input")
else:
    s = 0
    for i in range(1, n):
        if n % i == 0:
            s += i  
    if s == n and n != 0:
        print(f"The Number {float(n)} is a Perfect Number.")
    else:
        print(f"The Number {float(n)} is a Not Perfect Number.")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna
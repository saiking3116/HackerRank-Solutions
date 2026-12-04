# Enter your code here. Read input from STDIN. Print 
output to STDOU
n = int(input().strip())
series = []
odd_val = 2
even_val = 3

for i in range(1, n + 1):
    if i % 2 == 1:
        series.append(str(odd_val))
        odd_val += 2
    else:
        series.append(str(even_val))
        even_val += 3

print(f"Number series from 1 to {n} is {' '.join(series)}
")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna
# Enter your code here. Read input from STDIN. 
Print output to STDOUT
n = int(input())

a = []

for i in range(n):
    b = list(map(int, input().split()))
    a.append(b)

for i in range(n):
    for j in range(i + 1, n):
        a[i][j], a[j][i] = a[j][i], a[i][j]

for i in range(n):
    a[i].reverse()

print("After Rotation")

for i in range(n):
    print(*a[i])

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna
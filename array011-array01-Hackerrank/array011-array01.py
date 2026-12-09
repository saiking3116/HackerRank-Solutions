n = int(input().strip())
arr = list(map(int, input().split()))
best = arr[-1]
ans = [best]
for i in range(n - 2, -1, -1):
  if arr[i] > best:
    best = arr[i]
    ans.append(best)
ans.sort()
print("The Best Leaders are", *ans)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna
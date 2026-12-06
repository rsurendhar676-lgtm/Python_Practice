capacity = int(input())
n = int(input())
a = list(map(int, input().split()))
total = 0
count = 0
for i in range(n):
    if total + a[i] <= capacity:
        total += a[i]
        count += 1
    else:
        break
if count == n:
    print("ALL IN", total)
else:
    print(count, total, "WAITING", n - count)
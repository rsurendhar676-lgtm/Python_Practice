
n = int(input())
a = list(map(int, input().split()))
seen = []
proxy = 0
for i in range(len(a)):
    if a[i] < 1 or a[i] > n:
        proxy += 1
    elif a[i] in seen:
        proxy += 1
    else:
        seen.append(a[i])
absent = []
for i in range(1, n + 1):
    if i not in seen:
        absent.append(i)
if len(absent) == 0:
    print("Absent: none")
else:
    print("Absent:", *absent)
print("Proxy:", proxy)
n, b = map(int, input().split())
a = list(map(int, input().split()))
d = {0: 1}
total = 0
count = 0
longest = 0
for i in range(n):
    total += a[i]
    need = total - b
    if need in d:
        count += d[need]
    if total in d:
        d[total] += 1
    else:
        d[total] = 1
    if need == 0:
        length = i + 1
        if length > longest:
            longest = length
print(count, longest) if count > 0 else print("NO STREAK")
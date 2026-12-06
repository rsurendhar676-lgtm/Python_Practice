n = int(input())
a = list(map(int, input().split()))
count = 1
max_count = 1
start = 1
temp = 1
for i in range(1, n):
    if a[i] > a[i - 1]:
        count += 1
        if count > max_count:
            max_count = count
            start = temp
    else:
        count = 1
        temp = i + 1
print(max_count, start)
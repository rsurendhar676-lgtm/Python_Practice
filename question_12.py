n = int(input())
a = input().split()
d = {}
left = 0
max_len = 0
start = 0
for i in range(n):
    word = a[i].lower()
    if word in d and d[word] >= left:
        left = d[word] + 1
    d[word] = i
    length = i - left + 1
    if length > max_len:
        max_len = length
        start = left
print(max_len)
for i in range(start, start + max_len):
    print(a[i], end=" ")
print()
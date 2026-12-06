s = input()

d = {}
types = len(set(s))

left = 0
count = 0
min_len = len(s) + 1
start = 0

for i in range(len(s)):
    ch = s[i]

    if ch not in d:
        d[ch] = 0

    if d[ch] == 0:
        count += 1

    d[ch] += 1

    while count == types:
        length = i - left + 1

        if length < min_len:
            min_len = length
            start = left

        d[s[left]] -= 1

        if d[s[left]] == 0:
            count -= 1

        left += 1

print(min_len, start + 1)
print(s[start:start + min_len])
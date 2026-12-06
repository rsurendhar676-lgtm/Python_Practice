s = input()
keys = {}
letters = "abcdefghijklmnopqrstuvwxyz"
k = 2
count = 0
for i in range(len(letters)):
    if count == 3:
        k += 1
        count = 0
    if letters[i] == 's' or letters[i] == 'z':
        if letters[i] == 's':
            k = 7
        else:
            k = 9
    keys[letters[i]] = (str(k), count + 1)
    count += 1
result = []
total = 0
prev = ""
for ch in s:
    if ch == ' ':
        result.append('0')
        total += 1
        prev = ""
    else:
        key, times = keys[ch]

        if prev == key:
            total += 2

        result.append(key * times)
        total += times
        prev = key
print(" ".join(result))
print(total)
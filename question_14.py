t = int(input())

for j in range(t):
    s = input()
    a = list(s)

    i = len(a) - 2

    while i >= 0 and a[i] >= a[i + 1]:
        i -= 1

    if i == -1:
        print("NO UPGRADE")
    else:
        k = len(a) - 1

        while a[k] <= a[i]:
            k -= 1

        a[i], a[k] = a[k], a[i]

        left = i + 1
        right = len(a) - 1

        while left < right:
            a[left], a[right] = a[right], a[left]
            left += 1
            right -= 1

        new = "".join(a)

        difference = int(new) - int(s)

        print(new, difference)
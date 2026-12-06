t = int(input())
for j in range(t):
    n = input()
    num = int(n) + 1
    while True:
        if num > 999999:
            num = 0
        s = str(num)
        while len(s) < 6:
            s = '0' + s
        flag = True
        for i in range(3):
            if s[i] != s[5 - i]:
                flag = False
                break
        if flag:
            break
        num += 1
    old = int(n)
    print(s, (num - old) % 1000000)
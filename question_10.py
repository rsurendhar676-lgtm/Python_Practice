n = int(input())
a = list(map(int, input().split()))
total = 0
for i in range(n):
    total += a[i]
if total % n != 0:
    print(-1)
else:
    avg = total // n
    balance = 0
    moves = 0
    for i in range(n - 1):
        balance += a[i] - avg
        moves += abs(balance)
    print(moves)
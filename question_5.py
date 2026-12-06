a = input().split()
total = 0
runs = 0
wickets = 0
balls = 0
over = 1
for i in range(len(a)):
    if a[i] == 'W':
        wickets += 1
        balls += 1
    elif a[i] == 'Wd' or a[i] == 'Nb':
        runs += 1
        total += 1
    else:
        r = int(a[i])
        runs += r
        total += r
        balls += 1
    if balls == 6:
        print("Over", str(over) + ":", runs,
              "runs, Score", str(total) + "/" + str(wickets))
        over += 1
        runs = 0
        balls = 0
if balls > 0:
    print("Over", str(over), "(" + str(balls) + " balls):",
          str(runs) + " runs, Score", str(total) + "/" + str(wickets))
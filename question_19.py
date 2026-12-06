balance = int(input())
n = int(input())

done = 0
blocked = 0
spent = 0

for i in range(1, n + 1):
    a, b, hour = map(int, input().split())

    stations = abs(a - b)

    fare = 10 + (stations * 2)

    if 8 <= hour <= 10 or 17 <= hour <= 19:
        fare += 5

    if balance >= fare:
        balance -= fare
        spent += fare
        done += 1

        print("Trip", str(i) + ":", fare, "| Balance", balance)

    else:
        blocked += 1

        print("Trip", str(i) + ": BLOCKED (need",
              str(fare) + ", have", str(balance) + ")")

print("Done", str(done) + ", Blocked", str(blocked) + ", Spent", spent)
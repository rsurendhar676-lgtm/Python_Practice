n = int(input())

cars = {}
total = 0

for i in range(n):
    a = input().split()

    action = a[0]
    name = a[1]
    hour, minute = map(int, a[2].split(":"))

    time = hour * 60 + minute

    if action == "IN":
        if name in cars:
            print(name, "ALREADY INSIDE")
        else:
            cars[name] = time

    else:
        if name not in cars:
            print(name, "NOT FOUND")
        else:
            duration = time - cars[name]

            hours = duration // 60

            if duration % 60 != 0:
                hours += 1

            fine = 20 + (hours - 1) * 10

            print(name, "paid", fine, "for", duration, "min")

            total += fine
            del cars[name]

print("Still inside:", len(cars))
print("Collected:", total)
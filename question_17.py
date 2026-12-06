n = int(input())

topper = ""
max_total = -1

for i in range(n):
    a = input().split()

    name = a[0]
    marks = []

    for j in range(1, 6):
        marks.append(int(a[j]))

    total = 0
    failed = 0
    pos = -1

    for j in range(5):
        total += marks[j]

        if marks[j] < 35:
            failed += 1
            pos = j

    if failed == 0:
        result = "PASS"

    elif failed == 1 and marks[pos] >= 30:
        total += 35 - marks[pos]
        result = "PASS (Grace)"

    else:
        result = "FAIL"

    print(name + ":", "Total", total, ",", result)

    if result != "FAIL" and total > max_total:
        max_total = total
        topper = name

if topper == "":
    print("Topper: none")
else:
    print("Topper:", topper)
r, s = map(int, input().split())
n = int(input())

seats = []

for i in range(r):
    row = []

    for j in range(s):
        row.append(".")

    seats.append(row)

for i in range(n):
    a = input().split()

    if a[0] == "BOOK":
        row = ord(a[1]) - 65
        start = int(a[2]) - 1
        count = int(a[3])

        flag = True

        if start + count > s:
            flag = False
        else:
            for j in range(start, start + count):
                if seats[row][j] == "X":
                    flag = False
                    break

        if flag:
            for j in range(start, start + count):
                seats[row][j] = "X"

            print("BOOKED", a[1] + str(start + 1),
                  "to", a[1] + str(start + count))
        else:
            print("FAILED")

    else:
        count = int(a[1])
        flag = False

        for j in range(r):
            for k in range(s - count + 1):
                free = True

                for x in range(k, k + count):
                    if seats[j][x] == "X":
                        free = False
                        break

                if free:
                    for x in range(k, k + count):
                        seats[j][x] = "X"

                    row_name = chr(65 + j)

                    print("BEST", row_name + str(k + 1),
                          "to", row_name + str(k + count))

                    flag = True
                    break

            if flag:
                break

        if flag == False:
            print("HOUSEFULL")

for i in range(r):
    print(chr(65 + i), "".join(seats[i]))
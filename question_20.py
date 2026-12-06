n = int(input())

bank = {}

for i in range(n):
    a = input().split()

    action = a[0]

    if action == "OPEN":
        name = a[1]
        amount = int(a[2])

        if name in bank or amount < 500:
            print(name, "CANNOT OPEN")
        else:
            bank[name] = amount
            print(name, "OPENED", amount)

    elif action == "DEPOSIT":
        name = a[1]
        amount = int(a[2])

        if name not in bank:
            print(name, "NO ACCOUNT")
        else:
            bank[name] += amount
            print(name, "BALANCE", bank[name])

    elif action == "WITHDRAW":
        name = a[1]
        amount = int(a[2])

        if name not in bank:
            print(name, "NO ACCOUNT")
        elif bank[name] - amount < 500:
            print(name, "INSUFFICIENT")
        else:
            bank[name] -= amount
            print(name, "BALANCE", bank[name])

    elif action == "TRANSFER":
        sender = a[1]
        receiver = a[2]
        amount = int(a[3])

        if sender not in bank:
            print(sender, "NO ACCOUNT")
        elif receiver not in bank:
            print(receiver, "NO ACCOUNT")
        elif bank[sender] - amount < 500:
            print(sender, "INSUFFICIENT")
        else:
            bank[sender] -= amount
            bank[receiver] += amount
            print(sender, "SENT", amount, "TO", receiver)

for name in sorted(bank):
    print(name, bank[name])
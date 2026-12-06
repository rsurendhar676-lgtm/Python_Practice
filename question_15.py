a = input().upper().split()

codes = ["T", "C", "S", "V", "P"]
names = ["Tea", "Coffee", "Samosa", "Vada", "Puff"]
prices = [10, 15, 12, 8, 20]

qty = [0, 0, 0, 0, 0]
invalid = 0
total = 0

for i in range(len(a)):
    if a[i] in codes:
        pos = codes.index(a[i])
        qty[pos] += 1
    else:
        invalid += 1

for i in range(5):
    if qty[i] > 0:
        amount = qty[i] * prices[i]
        total += amount
        print(names[i], "x", qty[i], "=", amount)

print("Invalid codes:", invalid)
print("Total:", total)
p = int(input())
n = int(input())
a = input().split()
seen = []
longest = a[0]
flag = False
for i in range(n):
    word = a[i].lower()
    player = (i % p) + 1
    if len(word) < 3:
        print("Player", player, "loses at turn",
              i + 1, ": TOO SHORT")
        flag = True
        break
    if i > 0:
        prev = a[i - 1].lower()
        if word[0] != prev[-1]:
            print("Player", player, "loses at turn",
                  i + 1, ": WRONG START")
            flag = True
            break
    if word in seen:
        print("Player", player, "loses at turn",
              i + 1, ": REPEATED")
        flag = True
        break
    seen.append(word)
    if len(word) > len(longest):
        longest = a[i]
if flag == False:
    print("No one lost. Longest word:", longest)
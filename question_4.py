date = input()
day = int(date[:2])
month = int(date[3:])
days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
if month < 1 or month > 12 or day < 1 or day > 31:
    print("Invalid Date")
else:
    if day > days[month - 1]:
        print("Invalid Date")
    else:
        total = day
        for i in range(month - 1):
            total += days[i]
        week = ["Thursday", "Friday", "Saturday",
                "Sunday", "Monday", "Tuesday", "Wednesday"]
        name = week[(total - 1) % 7]
        if name == "Saturday" or name == "Sunday":
            print(name, "Day", total, "Holiday")
        else:
            print(name, "Day", total, "Working")
رنامه صندوق پارکینگ

FREE_MINUTES = 15
FIRST_HOUR = 20000
NEXT_HOUR = 15000
DAILY_CAP = 150000

count = 0
free_count = 0
total = 0
max_fee = -1
max_plate = ""

while True:
    plate = input("Plate: ").strip()

    if plate == "end":
        break

    if plate == "":
        print("Plate can not be empty!")
        continue
    while True:
        text = input("Minutes parked: ").strip()
        if text.isdecimal() and int(text) > 0:
            minutes = int(text)
            break
        print("Please enter a positive number!")
    if minutes <= FREE_MINUTES:
        fee = 0
        free_count = free_count + 1
    else:
        hours = (minutes + 59) // 60
        fee = FIRST_HOUR + (hours - 1) * NEXT_HOUR
        if fee > DAILY_CAP:
            fee = DAILY_CAP

    print("Plate:", plate, "- Fee:", fee, "Toman")

    count = count + 1
    total = total + fee

    if fee > max_fee:
        max_fee = fee
        max_plate = plate
if count == 0:
    print("No cars were recorded.")
else:
    average = total / count
    print("Number of cars:", count)
    print("Free cars:", free_count)
    print("Total income:", total)
    print("Highest fee:", max_fee, "Plate:", max_plate)
    print(f"Average fee: {average:.2f}")


from random import choices

POOL = (15, 23, 32, 46, 59, 67, 75, 84, 9, 0, 'A', 'Z', 'M', 'D', 'X')

win = choices(POOL, k=4)

print("Any ticket matching these four numbers win.")
print(f"{[num for num in win]}")

count = 0;
while True:
    my_ticket = choices(POOL, k=4)

    if my_ticket == win:
        print(f"My ticket {[num for num in my_ticket]}")
        break

    count += 1

print(f"The loop ran {count} times to win the lottery.")
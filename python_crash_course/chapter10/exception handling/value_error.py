def add(num1, num2):
    print(f"Sum: {num1+num2}")

while True:
    try:
        num1 = int(input("Enter a number: "))
        num2 = int(input("Enter another number: "))

    except ValueError:
        print("Sorry, Only numbers are accepted. Please try again with numbers.")
        continue
    else:
        add(num1, num2)
        break

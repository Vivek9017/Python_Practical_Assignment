num = int(input("Enter a number: "))

if num % 2 == 0:
    print(num, "is Even")
else:
    print(num, "is Odd")

if num > 0:
    print("It is positive")
elif num < 0:
    print("It is negative")
else:
    print("It is zero")

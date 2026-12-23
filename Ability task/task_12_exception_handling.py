while True:
    try:
        age = int(input("Enter your age (1-120): "))
        if age < 1 or age > 120:
            raise ValueError("Age should be between 1 and 120")
    except ValueError as e:
        print("Invalid input:", e)
    else:
        print("Age saved:", age)
        break

try:
    x = float(input("Enter numerator: "))
    y = float(input("Enter denominator: "))
    ans = x / y
except ValueError:
    print("Please enter numbers only")
except ZeroDivisionError:
    print("Cannot divide by zero")
else:
    print("Result:", ans)
finally:
    print("Done")

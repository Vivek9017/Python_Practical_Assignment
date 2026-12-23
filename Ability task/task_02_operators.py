a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print("\nArithmetic Operations:")
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
if b != 0:
    print("Division:", a / b)
    print("Floor Division:", a // b)
    print("Modulus:", a % b)
else:
    print("Cannot divide by zero")
print("Power:", a ** b)

print("\nComparison Operations:")
print(a, "==", b, ":", a == b)
print(a, "!=", b, ":", a != b)
print(a, ">", b, ":", a > b)
print(a, "<", b, ":", a < b)
print(a, ">=", b, ":", a >= b)
print(a, "<=", b, ":", a <= b)

print("\nLogical Operations:")
print("Both positive:", a > 0 and b > 0)
print("At least one positive:", a > 0 or b > 0)
print("Not equal:", not (a == b))

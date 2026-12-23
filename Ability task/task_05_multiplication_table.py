choice = input("Enter 1 for single table or 2 for range of tables: ")

if choice == "1":
    n = int(input("Enter number: "))
    limit = int(input("Up to: "))
    for i in range(1, limit + 1):
        print(f"{n} x {i} = {n * i}")
elif choice == "2":
    start = int(input("Start number: "))
    end = int(input("End number: "))
    limit = int(input("Up to: "))
    for n in range(start, end + 1):
        print(f"\nTable of {n}")
        i = 1
        while i <= limit:
            print(f"{n} x {i} = {n * i}")
            i += 1
else:
    print("Invalid option")

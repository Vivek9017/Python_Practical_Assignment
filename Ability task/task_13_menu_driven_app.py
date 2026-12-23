tasks = []


def add_task():
    title = input("Task name: ").strip()
    if title:
        tasks.append({"title": title, "done": False})
        print("Task added")
    else:
        print("Task name cannot be empty")


def show_tasks():
    if not tasks:
        print("No tasks yet")
        return
    for i, t in enumerate(tasks, start=1):
        status = "Done" if t["done"] else "Pending"
        print(f"{i}. {t['title']} [{status}]")


def complete_task():
    show_tasks()
    if not tasks:
        return
    try:
        num = int(input("Task number to mark done: "))
        if 1 <= num <= len(tasks):
            tasks[num - 1]["done"] = True
            print("Marked as done")
        else:
            print("Invalid number")
    except ValueError:
        print("Enter a valid number")


def remove_task():
    show_tasks()
    if not tasks:
        return
    try:
        num = int(input("Task number to delete: "))
        if 1 <= num <= len(tasks):
            removed = tasks.pop(num - 1)
            print("Deleted:", removed["title"])
        else:
            print("Invalid number")
    except ValueError:
        print("Enter a valid number")


while True:
    print("\n1. Add task")
    print("2. View tasks")
    print("3. Mark task done")
    print("4. Delete task")
    print("5. Exit")

    choice = input("Choose (1-5): ").strip()
    match choice:
        case "1":
            add_task()
        case "2":
            show_tasks()
        case "3":
            complete_task()
        case "4":
            remove_task()
        case "5":
            print("Bye!")
            break
        case _:
            print("Please enter 1 to 5")

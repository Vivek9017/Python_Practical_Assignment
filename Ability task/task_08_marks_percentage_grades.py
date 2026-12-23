def total_marks(marks):
    if not marks:
        return 0
    return marks[0] + total_marks(marks[1:])


def get_percentage(total, out_of=500):
    return round((total / out_of) * 100, 2)


def get_grade(pct):
    if pct >= 90:
        return "A+"
    elif pct >= 80:
        return "A"
    elif pct >= 70:
        return "B"
    elif pct >= 60:
        return "C"
    elif pct >= 50:
        return "D"
    else:
        return "F"


def show_result(name, marks):
    total = total_marks(marks)
    pct = get_percentage(total, out_of=len(marks) * 100)
    grade = get_grade(pct)
    status = "Pass" if all(m >= 35 for m in marks) else "Fail"
    print(f"{name}: Total={total}/{len(marks)*100}, Percentage={pct}%, Grade={grade}, Status={status}")
    return pct


data = [
    ("Vivek", [92, 88, 84, 95, 81]),
    ("Diya", [76, 70, 79, 82, 68]),
    ("Kabir", [55, 30, 62, 58, 49])
]

results = []
for name, marks in data:
    pct = show_result(name, marks)
    results.append((name, pct))

results.sort(key=lambda x: x[1], reverse=True)
print("\nTopper:", results[0][0], "-", results[0][1], "%")

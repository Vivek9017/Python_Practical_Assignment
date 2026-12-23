students = []


def add_student(sid, name, course, skills):
    students.append({
        "id": sid,
        "name": name,
        "course": course,
        "skills": set(skills)
    })
    print("Added:", name)


def show_students():
    if not students:
        print("No students found")
        return
    for s in students:
        print(s["id"], "-", s["name"], "|", s["course"], "|", ", ".join(sorted(s["skills"])))


def update_student(sid, new_course):
    for s in students:
        if s["id"] == sid:
            s["course"] = new_course
            print("Updated:", sid)
            return
    print("Student not found")


def delete_student(sid):
    for s in students:
        if s["id"] == sid:
            students.remove(s)
            print("Deleted:", sid)
            return
    print("Student not found")


add_student("S101", "Ananya", "AIML", ["Python", "SQL", "HTML"])
add_student("S102", "Rohan", "Data Science", ["Python", "Pandas", "Git"])
add_student("S103", "Meera", "Web Dev", ["HTML", "CSS", "JavaScript"])

print("\nAll students:")
show_students()

print("\nUpdating S102:")
update_student("S102", "Python & AI")
show_students()

print("\nDeleting S103:")
delete_student("S103")
show_students()

names = [s["name"] for s in students]
all_skills = {sk for s in students for sk in s["skills"]}
id_map = {s["id"]: s["name"] for s in students}
print("\nNames:", names)
print("ID map:", id_map)
print("All skills:", sorted(all_skills))

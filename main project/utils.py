def get_grade_remark(grade):
    match grade:
        case "A+":
            return "Outstanding"
        case "A":
            return "Excellent"
        case "B":
            return "Very Good"
        case "C":
            return "Good"
        case "D":
            return "Satisfactory"
        case "F":
            return "Needs Improvement"
        case _:
            return "No Marks Recorded"


def get_attendance_label(status):
    match status.upper():
        case "P":
            return "Present"
        case "A":
            return "Absent"
        case "L":
            return "Late"
        case _:
            return "Unknown"


def prompt_int(prompt, allow_blank=False):
    while True:
        raw = input(prompt).strip()
        if allow_blank and raw == "":
            return None
        try:
            return int(raw)
        except ValueError:
            print("Invalid input. Please enter an integer.")


def prompt_float(prompt):
    while True:
        raw = input(prompt).strip()
        try:
            return float(raw)
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def print_header(title):
    line = "=" * 72
    print(f"\n{line}")
    print(title.center(72))
    print(line)


def print_students_table(students):
    if not students:
        print("No student records found.")
        return
    print(
        f"\n{'ID':<8} {'Name':<20} {'Role':<8} {'Course':<22} {'Sem':<4} {'Score%':<8} {'Att%'}"
    )
    print("-" * 82)
    for student in students:
        att_pct = student.get_attendance_stats()["percentage"]
        score_str = f"{student.get_percentage():.1f}" if student.marks else "N/A"
        print(
            f"{student.person_id:<8} {student.name:<20} {student.get_role():<8} "
            f"{student.course:<22} {student.semester:<4} {score_str:<8} {att_pct:.1f}"
        )


def print_student_profile(student):
    att = student.get_attendance_stats()
    grade = student.get_grade()
    print_header(f"STUDENT PROFILE - {student.person_id}")
    print(f"Name         : {student.name}")
    print(f"Role         : {student.get_role()}")
    print(f"Email        : {student.email}")
    print(f"Phone        : {student.phone}")
    print(f"Course       : {student.course}")
    print(f"Semester     : {student.semester}")
    print(f"Skills       : {', '.join(student.skills) if student.skills else 'None'}")
    print(f"Registered   : {student.registered_at}")
    print(f"Marks        : {student.marks if student.marks else 'No marks recorded'}")
    print(f"Percentage   : {student.get_percentage():.2f}% | Grade: {grade} ({get_grade_remark(grade)})")
    print(
        f"Attendance   : {att['percentage']:.2f}% "
        f"(Present: {att['present']}, Late: {att['late']}, Absent: {att['absent']}, Total: {att['total']})"
    )
    if student.internship:
        info = student.internship
        print("\n--- Internship Details ---")
        print(f"Program      : {info['program_id']} - {info['title']} ({info['domain']})")
        print(f"Duration     : {info['duration_weeks']} weeks ({info['start_date']} to {info['end_date']})")
        print(f"Stipend      : INR {info['stipend']}")
        print(f"Status       : {info['status']}")
        print(f"Skill Match  : {', '.join(info['matched_skills']) or 'None'}")
        print(f"To Learn     : {', '.join(info['missing_skills']) or 'None'}")
    else:
        print("\nInternship   : Not Enrolled")


def print_programs_table(programs):
    print(f"\n{'ID':<7} {'Title':<32} {'Domain':<16} {'Weeks':<6} {'Stipend':<10} {'Required Skills'}")
    print("-" * 105)
    for pid, title, domain, weeks, stipend, skills in programs:
        print(
            f"{pid:<7} {title:<32} {domain:<16} {weeks:<6} INR {stipend:<6} {', '.join(skills)}"
        )

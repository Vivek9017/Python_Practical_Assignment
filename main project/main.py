from services import INTERNSHIP_PROGRAMS, StudentManagementService
from utils import (
    get_attendance_label,
    get_grade_remark,
    print_header,
    print_programs_table,
    print_student_profile,
    print_students_table,
    prompt_float,
    prompt_int,
)


def handle_register(service):
    print_header("STUDENT REGISTRATION")
    student_id = input("Student ID (e.g., ST101): ").strip()
    name = input("Full Name: ").strip()
    email = input("Email: ").strip()
    phone = input("Phone (10 digits): ").strip()
    course = input("Course: ").strip()
    semester = prompt_int("Semester (1-8): ")
    skills_raw = input("Skills (comma-separated, optional): ").strip()
    skills = [s.strip() for s in skills_raw.split(",") if s.strip()] if skills_raw else []
    ok, message = service.register_student(student_id, name, email, phone, course, semester, skills)
    print(f"\n[{'SUCCESS' if ok else 'ERROR'}] {message}")


def handle_view_all(service):
    print_header("ALL REGISTERED STUDENTS")
    print("1. View All Students")
    print("2. Filter by Course (Generator Stream)")
    option = input("Select option (1-2, default 1): ").strip() or "1"
    if option == "2":
        keyword = input("Enter course keyword: ").strip()
        filtered = list(service.stream_students_by_course(keyword))
        print_students_table(filtered)
    else:
        print_students_table(service.get_all_students())


def handle_search(service):
    print_header("SEARCH STUDENT")
    student_id = input("Enter Student ID to search: ").strip()
    student = service.search_student_by_id(student_id)
    if student:
        print_student_profile(student)
    else:
        print(f"[NOT FOUND] No student found with ID '{student_id.upper()}'.")


def handle_update(service):
    print_header("UPDATE STUDENT INFORMATION")
    student_id = input("Enter Student ID to update: ").strip()
    student = service.search_student_by_id(student_id)
    if not student:
        print(f"[ERROR] Student ID '{student_id.upper()}' not found.")
        return

    print("Leave a field blank to keep the current value.")
    name = input(f"Name [{student.name}]: ").strip() or None
    email = input(f"Email [{student.email}]: ").strip() or None
    phone = input(f"Phone [{student.phone}]: ").strip() or None
    course = input(f"Course [{student.course}]: ").strip() or None
    semester = prompt_int(f"Semester [{student.semester}]: ", allow_blank=True)
    skills_raw = input(f"Skills [{', '.join(student.skills)}]: ").strip()
    skills = [s.strip() for s in skills_raw.split(",") if s.strip()] if skills_raw else None

    ok, message = service.update_student(student_id, name, email, phone, course, semester, skills)
    print(f"\n[{'SUCCESS' if ok else 'ERROR'}] {message}")


def handle_delete(service):
    print_header("DELETE STUDENT RECORD")
    student_id = input("Enter Student ID to delete: ").strip()
    student = service.search_student_by_id(student_id)
    if not student:
        print(f"[ERROR] Student ID '{student_id.upper()}' not found.")
        return

    confirm = input(f"Are you sure you want to delete {student.name} ({student.person_id})? (y/n): ").strip().lower()
    if confirm == "y":
        ok, message = service.delete_student(student_id)
        print(f"\n[{'SUCCESS' if ok else 'ERROR'}] {message}")
    else:
        print("Deletion cancelled.")


def handle_internship(service):
    print_header("INTERNSHIP PROGRAM REGISTRATION")
    print_programs_table(INTERNSHIP_PROGRAMS)
    student_id = input("\nEnter Student ID: ").strip()
    program_id = input("Enter Program ID (e.g., INT01): ").strip()
    start_date = input("Start Date YYYY-MM-DD (blank for today): ").strip() or None
    ok, message = service.register_internship(student_id, program_id, start_date)
    print(f"\n[{'SUCCESS' if ok else 'ERROR'}] {message}")


def handle_attendance(service):
    while True:
        print_header("ATTENDANCE MANAGEMENT")
        print("1. Mark Attendance")
        print("2. View Student Attendance History")
        print("3. Back to Main Menu")
        choice = input("Select option (1-3): ").strip()

        match choice:
            case "1":
                student_id = input("Enter Student ID: ").strip()
                status = input("Status (P = Present, A = Absent, L = Late): ").strip()
                date_str = input("Date YYYY-MM-DD (blank for today): ").strip() or None
                ok, message = service.mark_attendance(student_id, status, date_str)
                print(f"\n[{'SUCCESS' if ok else 'ERROR'}] {message}")
            case "2":
                student_id = input("Enter Student ID: ").strip()
                student = service.search_student_by_id(student_id)
                if not student:
                    print(f"[ERROR] Student ID '{student_id.upper()}' not found.")
                    continue
                stats = student.get_attendance_stats()
                print(f"\nAttendance Report for {student.name} ({student.person_id}):")
                print(
                    f"Total: {stats['total']} | Present: {stats['present']} | "
                    f"Late: {stats['late']} | Absent: {stats['absent']} | "
                    f"Percentage: {stats['percentage']:.2f}%"
                )
                if stats["total"] > 0 and stats["percentage"] < 75.0:
                    print("ALERT: Attendance is below the 75% threshold.")
                for date_key in sorted(student.attendance.keys()):
                    label = get_attendance_label(student.attendance[date_key])
                    print(f"  {date_key} : {label}")
            case "3":
                break
            case _:
                print("Invalid option. Please choose 1-3.")


def handle_marks(service):
    while True:
        print_header("MARKS & PERFORMANCE MANAGEMENT")
        print("1. Add / Update Subject Mark")
        print("2. View Student Performance Report")
        print("3. View Ranked Leaderboard")
        print("4. Back to Main Menu")
        choice = input("Select option (1-4): ").strip()

        match choice:
            case "1":
                student_id = input("Enter Student ID: ").strip()
                subject = input("Subject Name: ").strip()
                score = prompt_float("Score (0-100): ")
                ok, message = service.add_or_update_mark(student_id, subject, score)
                print(f"\n[{'SUCCESS' if ok else 'ERROR'}] {message}")
            case "2":
                student_id = input("Enter Student ID: ").strip()
                student = service.search_student_by_id(student_id)
                if not student:
                    print(f"[ERROR] Student ID '{student_id.upper()}' not found.")
                    continue
                print(f"\nPerformance Report for {student.name} ({student.person_id}):")
                if not student.marks:
                    print("No marks recorded yet.")
                    continue
                for subject, score in student.marks.items():
                    print(f"  {subject:<20} : {score:.2f} / 100")
                grade = student.get_grade()
                print("-" * 36)
                print(f"Total Marks : {student.get_total_marks():.2f} / {len(student.marks) * 100}")
                print(f"Percentage  : {student.get_percentage():.2f}%")
                print(f"Grade       : {grade} ({get_grade_remark(grade)})")
            case "3":
                ranked = service.get_ranked_students()
                if not ranked:
                    print("No students with recorded marks yet.")
                    continue
                print(f"\n{'Rank':<6} {'ID':<8} {'Name':<22} {'Percent':<10} {'Grade'}")
                print("-" * 55)
                for rank, student in enumerate(ranked, start=1):
                    print(
                        f"{rank:<6} {student.person_id:<8} {student.name:<22} "
                        f"{student.get_percentage():<10.2f} {student.get_grade()}"
                    )
            case "4":
                break
            case _:
                print("Invalid option. Please choose 1-4.")


def handle_dashboard(service):
    stats = service.get_dashboard_stats()
    print_header("SYSTEM DASHBOARD & ANALYTICS")
    print(f"Total Students         : {stats['total_students']}")
    print(f"Enrolled Interns       : {stats['total_interns']}")
    print(f"Regular Students       : {stats['non_interns']}")
    print(f"Average Score (%)      : {stats['average_percentage']:.2f}%")
    print(f"Unique Courses         : {', '.join(stats['unique_courses']) or 'None'}")
    print(f"Unique Skills Tracked  : {', '.join(stats['unique_skills']) or 'None'}")
    print(f"Low Attendance (<75%)  : {', '.join(stats['low_attendance_ids']) or 'None'}")
    if stats["course_counts"]:
        print("\nStudents per Course:")
        for course, count in stats["course_counts"].items():
            print(f"  {course:<28} : {count}")


def handle_logs(service):
    print_header("RECENT ACTIVITY LOG")
    logs = service.get_activity_logs(limit=15)
    if not logs:
        print("No activity recorded yet.")
        return
    for entry in logs:
        print(entry)


def show_main_menu():
    print("\n" + "=" * 54)
    print("STUDENT & INTERNSHIP MANAGEMENT SYSTEM".center(54))
    print("=" * 54)
    print(" 1. Register New Student")
    print(" 2. View All Students")
    print(" 3. Search Student by ID")
    print(" 4. Update Student Information")
    print(" 5. Delete Student Record")
    print(" 6. Internship Program Registration")
    print(" 7. Attendance Management")
    print(" 8. Marks & Performance Management")
    print(" 9. System Dashboard & Analytics")
    print("10. View Recent Activity Log")
    print("11. Save & Exit")
    print("=" * 54)


def main():
    service = StudentManagementService()
    try:
        while True:
            show_main_menu()
            choice = input("Enter your choice (1-11): ").strip()

            match choice:
                case "1":
                    handle_register(service)
                case "2":
                    handle_view_all(service)
                case "3":
                    handle_search(service)
                case "4":
                    handle_update(service)
                case "5":
                    handle_delete(service)
                case "6":
                    handle_internship(service)
                case "7":
                    handle_attendance(service)
                case "8":
                    handle_marks(service)
                case "9":
                    handle_dashboard(service)
                case "10":
                    handle_logs(service)
                case "11":
                    service.save()
                    print("All records saved. Exiting system. Goodbye!")
                    break
                case _:
                    print("Invalid choice. Please enter a number from 1 to 11.")
    except (KeyboardInterrupt, EOFError):
        service.save()
        print("\nSession ended. Records saved.")


if __name__ == "__main__":
    main()

from datetime import datetime, timedelta

from models import Intern, Student, StudentIterator
from storage import append_log, load_students_data, read_recent_logs, save_students_data
from validators import (
    validate_attendance_status,
    validate_date,
    validate_email,
    validate_mark,
    validate_name,
    validate_non_empty,
    validate_phone,
    validate_semester,
    validate_student_id,
)

INTERNSHIP_PROGRAMS = (
    ("INT01", "Python Full Stack Development", "Web & Backend", 12, 12000, ("Python", "Sql", "Html", "Css")),
    ("INT02", "Data Science & Analytics", "Data & AI", 16, 15000, ("Python", "Sql", "Pandas", "Statistics")),
    ("INT03", "Cloud & DevOps Engineering", "Infrastructure", 10, 14000, ("Linux", "Git", "Docker", "Python")),
    ("INT04", "Frontend Engineering", "UI Development", 8, 10000, ("Html", "Css", "Javascript", "Git")),
)


class StudentManagementService:
    def __init__(self):
        self.students = {}
        self.load()

    def load(self):
        raw_records = load_students_data()
        self.students = {}
        Student.student_count = 0
        for item in raw_records:
            student = Student.from_dict(item)
            self.students[student.person_id] = student

    def save(self):
        serialized = [student.to_dict() for student in self.students.values()]
        return save_students_data(serialized)

    def register_student(self, student_id, name, email, phone, course, semester, skills=None):
        sid = student_id.strip().upper()
        if not validate_student_id(sid):
            return False, "Student ID must start with 'ST' followed by at least 3 digits (e.g., ST101)."
        if sid in self.students:
            return False, f"Student ID '{sid}' already exists."
        if not validate_name(name):
            return False, "Invalid name. Use 2-50 alphabetic characters."
        if not validate_email(email):
            return False, "Invalid email format."
        if not validate_phone(phone):
            return False, "Phone number must be exactly 10 digits."
        if not validate_non_empty(course):
            return False, "Course cannot be empty."
        if not validate_semester(semester):
            return False, "Semester must be an integer between 1 and 8."

        student = Student(
            student_id=sid,
            name=name.strip().title(),
            email=email.strip().lower(),
            phone=phone.strip(),
            course=course.strip(),
            semester=semester,
            skills=skills or [],
        )
        self.students[sid] = student
        self.save()
        append_log(f"Registered student {sid} ({student.name}) in {student.course}.")
        return True, f"Student {sid} ({student.name}) registered successfully."

    def get_all_students(self):
        iterator = StudentIterator(sorted(self.students.values(), key=lambda s: s.person_id))
        return [student for student in iterator]

    def stream_students_by_course(self, course_keyword):
        needle = course_keyword.strip().lower()
        for student in self.students.values():
            if needle in student.course.lower():
                yield student

    def search_student_by_id(self, student_id):
        return self.students.get(student_id.strip().upper())

    def search_students_by_name(self, name_query):
        needle = name_query.strip().lower()
        return [s for s in self.students.values() if needle in s.name.lower()]

    def update_student(self, student_id, name=None, email=None, phone=None, course=None, semester=None, skills=None):
        student = self.search_student_by_id(student_id)
        if not student:
            return False, f"Student ID '{student_id}' not found."

        if name is not None and name.strip():
            if not validate_name(name):
                return False, "Invalid name format."
            student.name = name.strip().title()

        if email is not None and email.strip():
            if not validate_email(email):
                return False, "Invalid email format."
            student.email = email.strip().lower()

        if phone is not None and phone.strip():
            if not validate_phone(phone):
                return False, "Phone number must be 10 digits."
            student.phone = phone.strip()

        if course is not None and course.strip():
            student.course = course.strip()

        if semester is not None:
            if not validate_semester(semester):
                return False, "Semester must be between 1 and 8."
            student.semester = semester

        if skills is not None:
            student.skills = sorted(set(skill.strip().title() for skill in skills if skill.strip()))
            self._sync_internship_skills(student)

        self.save()
        append_log(f"Updated details for student {student.person_id}.")
        return True, f"Student {student.person_id} updated successfully."

    def delete_student(self, student_id):
        sid = student_id.strip().upper()
        if sid not in self.students:
            return False, f"Student ID '{sid}' not found."
        removed = self.students.pop(sid)
        self.save()
        append_log(f"Deleted student {sid} ({removed.name}).")
        return True, f"Student {sid} ({removed.name}) deleted successfully."

    def get_program_by_id(self, program_id):
        pid = program_id.strip().upper()
        for program in INTERNSHIP_PROGRAMS:
            if program[0] == pid:
                return program
        return None

    def _sync_internship_skills(self, student):
        if not student.internship:
            return
        program = self.get_program_by_id(student.internship.get("program_id", ""))
        if not program:
            return
        required_set = {s.strip().title() for s in program[5]}
        student_skills = {s.strip().title() for s in student.skills}
        student.internship["matched_skills"] = sorted(student_skills & required_set)
        student.internship["missing_skills"] = sorted(required_set - student_skills)

    def register_internship(self, student_id, program_id, start_date=None):
        student = self.search_student_by_id(student_id)
        if not student:
            return False, f"Student ID '{student_id}' not found."

        program = self.get_program_by_id(program_id)
        if not program:
            return False, f"Internship program '{program_id}' not found."

        if start_date is None or not start_date.strip():
            start_dt = datetime.now()
        elif validate_date(start_date):
            start_dt = datetime.strptime(start_date.strip(), "%Y-%m-%d")
        else:
            return False, "Invalid start date. Use YYYY-MM-DD format."

        pid, title, domain, weeks, stipend, required_skills = program
        end_dt = start_dt + timedelta(weeks=weeks)

        student_skills = {s.strip().title() for s in student.skills}
        required_set = {s.strip().title() for s in required_skills}
        matched_skills = sorted(student_skills & required_set)
        missing_skills = sorted(required_set - student_skills)

        internship_record = {
            "program_id": pid,
            "title": title,
            "domain": domain,
            "duration_weeks": weeks,
            "stipend": stipend,
            "start_date": start_dt.strftime("%Y-%m-%d"),
            "end_date": end_dt.strftime("%Y-%m-%d"),
            "status": "Active",
            "matched_skills": matched_skills,
            "missing_skills": missing_skills,
        }

        updated_data = student.to_dict()
        updated_data["internship"] = internship_record
        intern = Intern.from_dict(updated_data)
        Student.student_count = max(0, Student.student_count - 1)
        self.students[intern.person_id] = intern
        if not self.save():
            return False, "Failed to save internship registration."
        append_log(f"Enrolled {intern.person_id} in internship {pid} ({title}).")
        return True, (
            f"{intern.name} enrolled in '{title}' ({internship_record['start_date']} to "
            f"{internship_record['end_date']}). Matched skills: {', '.join(matched_skills) or 'None'}. "
            f"Recommended to learn: {', '.join(missing_skills) or 'None'}."
        )

    def mark_attendance(self, student_id, status, date_str=None):
        student = self.search_student_by_id(student_id)
        if not student:
            return False, f"Student ID '{student_id}' not found."

        normalized_status = status.strip().upper()
        if not validate_attendance_status(normalized_status):
            return False, "Invalid status. Use P (Present), A (Absent), or L (Late)."

        if date_str is None or not date_str.strip():
            target_date = datetime.now().strftime("%Y-%m-%d")
        elif validate_date(date_str):
            target_date = date_str.strip()
        else:
            return False, "Invalid date format. Use YYYY-MM-DD."

        student.attendance[target_date] = normalized_status
        self.save()
        append_log(f"Marked attendance for {student.person_id} on {target_date}: {normalized_status}.")
        return True, f"Attendance marked for {student.person_id} on {target_date} as '{normalized_status}'."

    def add_or_update_mark(self, student_id, subject, score):
        student = self.search_student_by_id(student_id)
        if not student:
            return False, f"Student ID '{student_id}' not found."
        if not validate_non_empty(subject):
            return False, "Subject name cannot be empty."
        if not validate_mark(score):
            return False, "Marks must be a number between 0 and 100."

        subject_key = subject.strip().title()
        student.marks[subject_key] = round(float(score), 2)
        self.save()
        append_log(f"Recorded mark for {student.person_id}: {subject_key} = {score}.")
        return True, f"Saved {subject_key}: {score} for {student.name}."

    def get_ranked_students(self):
        with_marks = [s for s in self.students.values() if s.marks]
        return sorted(with_marks, key=lambda s: s.get_percentage(), reverse=True)

    def get_dashboard_stats(self):
        all_students = list(self.students.values())
        total = len(all_students)
        enrolled_interns = sum(1 for s in all_students if s.internship)
        unique_courses = sorted({s.course for s in all_students})
        all_skills = sorted({skill for s in all_students for skill in s.skills})
        course_counts = {}
        for s in all_students:
            course_counts[s.course] = course_counts.get(s.course, 0) + 1

        avg_percentage = (
            round(sum(s.get_percentage() for s in all_students if s.marks) / sum(1 for s in all_students if s.marks), 2)
            if any(s.marks for s in all_students)
            else 0.0
        )
        low_attendance = [
            s.person_id
            for s in all_students
            if s.attendance and s.get_attendance_stats()["percentage"] < 75.0
        ]
        return {
            "total_students": total,
            "total_interns": enrolled_interns,
            "non_interns": total - enrolled_interns,
            "unique_courses": unique_courses,
            "course_counts": course_counts,
            "unique_skills": all_skills,
            "average_percentage": avg_percentage,
            "low_attendance_ids": low_attendance,
        }

    def get_activity_logs(self, limit=15):
        return read_recent_logs(limit=limit)

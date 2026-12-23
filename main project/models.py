from abc import ABC, abstractmethod
from datetime import datetime


class Person(ABC):
    def __init__(self, person_id, name, email, phone):
        self.person_id = person_id
        self.name = name
        self.__email = email
        self.__phone = phone

    @property
    def email(self):
        return self.__email

    @email.setter
    def email(self, value):
        if "@" not in value or "." not in value:
            raise ValueError("Invalid email address.")
        self.__email = value

    @property
    def phone(self):
        return self.__phone

    @phone.setter
    def phone(self, value):
        if not value.isdigit() or len(value) != 10:
            raise ValueError("Phone number must contain exactly 10 digits.")
        self.__phone = value

    @abstractmethod
    def get_role(self):
        pass

    @abstractmethod
    def get_summary(self):
        pass


class Student(Person):
    institution_name = "DevTech IT Solution"
    student_count = 0

    def __init__(
        self,
        student_id,
        name,
        email,
        phone,
        course,
        semester,
        skills=None,
        marks=None,
        attendance=None,
        internship=None,
        registered_at=None,
    ):
        super().__init__(student_id, name, email, phone)
        self.course = course
        self.semester = semester
        self.skills = sorted(set(s.strip().title() for s in (skills or []) if s.strip()))
        self.marks = dict(marks) if marks else {}
        self.attendance = dict(attendance) if attendance else {}
        self.internship = dict(internship) if internship else None
        self.registered_at = registered_at or datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        Student.student_count += 1

    def get_role(self):
        return "Intern" if self.internship else "Student"

    def calculate_total_recursive(self, values):
        if not values:
            return 0.0
        return values[0] + self.calculate_total_recursive(values[1:])

    def get_total_marks(self):
        return round(self.calculate_total_recursive(list(self.marks.values())), 2)

    def get_percentage(self):
        if not self.marks:
            return 0.0
        return round(self.get_total_marks() / len(self.marks), 2)

    def get_grade(self):
        pct = self.get_percentage()
        if not self.marks:
            return "N/A"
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
        return "F"

    def get_attendance_stats(self):
        total_days = len(self.attendance)
        if total_days == 0:
            return {"total": 0, "present": 0, "late": 0, "absent": 0, "percentage": 0.0}
        present = sum(1 for status in self.attendance.values() if status == "P")
        late = sum(1 for status in self.attendance.values() if status == "L")
        absent = sum(1 for status in self.attendance.values() if status == "A")
        percentage = round(((present + (0.5 * late)) / total_days) * 100, 2)
        return {
            "total": total_days,
            "present": present,
            "late": late,
            "absent": absent,
            "percentage": percentage,
        }

    def get_summary(self):
        internship_title = self.internship["title"] if self.internship else "Not Enrolled"
        att = self.get_attendance_stats()
        return (
            f"[{self.get_role()}] {self.person_id} | {self.name} | {self.course} (Sem {self.semester}) | "
            f"Score: {self.get_percentage():.2f}% ({self.get_grade()}) | "
            f"Attendance: {att['percentage']:.2f}% | Internship: {internship_title}"
        )

    def to_dict(self):
        return {
            "student_id": self.person_id,
            "name": self.name,
            "email": self.email,
            "phone": self.phone,
            "course": self.course,
            "semester": self.semester,
            "skills": self.skills,
            "marks": self.marks,
            "attendance": self.attendance,
            "internship": self.internship,
            "registered_at": self.registered_at,
        }

    @classmethod
    def from_dict(cls, data):
        internship = data.get("internship")
        target_cls = Intern if internship else cls
        if target_cls is Intern:
            return Intern(
                student_id=data["student_id"],
                name=data["name"],
                email=data["email"],
                phone=data["phone"],
                course=data["course"],
                semester=data["semester"],
                skills=data.get("skills", []),
                marks=data.get("marks", {}),
                attendance=data.get("attendance", {}),
                internship=internship,
                registered_at=data.get("registered_at"),
            )
        return cls(
            student_id=data["student_id"],
            name=data["name"],
            email=data["email"],
            phone=data["phone"],
            course=data["course"],
            semester=data["semester"],
            skills=data.get("skills", []),
            marks=data.get("marks", {}),
            attendance=data.get("attendance", {}),
            internship=None,
            registered_at=data.get("registered_at"),
        )


class Intern(Student):
    def get_role(self):
        return "Intern"

    def get_summary(self):
        base = super().get_summary()
        stipend = self.internship.get("stipend", 0) if self.internship else 0
        return f"{base} | Stipend: INR {stipend}"


class StudentIterator:
    def __init__(self, students):
        self._students = list(students)
        self._index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self._index >= len(self._students):
            raise StopIteration
        student = self._students[self._index]
        self._index += 1
        return student

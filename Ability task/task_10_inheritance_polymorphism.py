from abc import ABC, abstractmethod


class Person(ABC):
    def __init__(self, pid, name):
        self.pid = pid
        self.name = name

    @abstractmethod
    def role(self):
        pass

    def details(self):
        return f"{self.role()}: {self.name} ({self.pid})"


class Student(Person):
    def __init__(self, pid, name, course):
        super().__init__(pid, name)
        self.course = course

    def role(self):
        return "Student"

    def details(self):
        return f"{super().details()} - Course: {self.course}"


class Intern(Student):
    def __init__(self, pid, name, course, track, stipend):
        super().__init__(pid, name, course)
        self.track = track
        self.stipend = stipend

    def role(self):
        return "Intern"

    def details(self):
        return f"{super().details()}, Track: {self.track}, Stipend: {self.stipend}"


class Mentor(Person):
    def __init__(self, pid, name, subject):
        super().__init__(pid, name)
        self.subject = subject

    def role(self):
        return "Mentor"

    def details(self):
        return f"{super().details()} - Teaches: {self.subject}"


people = [
    Student("ST001", "Riya", "Full Stack"),
    Intern("IN101", "Arjun", "Python", "Backend", 12000),
    Mentor("MN201", "Dr. Kavita", "Python & DBMS")
]

for p in people:
    print(p.details())

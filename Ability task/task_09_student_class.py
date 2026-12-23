class Student:
    college = "DevTech IT Solution"
    count = 0

    def __init__(self, roll_no, name, course, email):
        self.roll_no = roll_no
        self.name = name
        self.course = course
        self.__email = email
        self.marks = {}
        Student.count += 1

    @property
    def email(self):
        return self.__email

    @email.setter
    def email(self, new_email):
        if "@" in new_email and "." in new_email:
            self.__email = new_email
        else:
            print("Invalid email")

    def add_mark(self, subject, score):
        if 0 <= score <= 100:
            self.marks[subject] = score
        else:
            print("Score must be between 0 and 100")

    def percentage(self):
        if not self.marks:
            return 0
        return round(sum(self.marks.values()) / len(self.marks), 2)

    def grade(self):
        p = self.percentage()
        if p >= 90:
            return "A+"
        elif p >= 80:
            return "A"
        elif p >= 70:
            return "B"
        elif p >= 60:
            return "C"
        elif p >= 50:
            return "D"
        return "F"

    def display(self):
        print(f"ID: {self.roll_no}, Name: {self.name}, Course: {self.course}")
        print(f"Email: {self.__email}, College: {Student.college}")
        print(f"Marks: {self.marks}")
        print(f"Percentage: {self.percentage()}%, Grade: {self.grade()}")
        print()


s1 = Student("ST001", "Vivek Sharma", "Full Stack Python", "vivek@example.com")
s1.add_mark("Python", 91)
s1.add_mark("DBMS", 86)
s1.add_mark("Web Dev", 94)

s2 = Student("ST002", "Priya Nair", "Data Analytics", "priya@example.com")
s2.add_mark("Python", 82)
s2.add_mark("SQL", 88)
s2.email = "priya.nair@example.com"

s1.display()
s2.display()
print("Total students:", Student.count)

# Python Programming Practical Assignment

**Department:** Full Stack Development  
**Technology:** Python (Standard Library Only)  
**Document ID:** DTS/FSD/PY/2026/001  
**Total Marks:** 100

## Folder Structure

```text
Python_Practical_Assignment/
├── Ability task/
│   ├── task_01_personal_info.py
│   ├── task_02_operators.py
│   ├── task_03_even_odd.py
│   ├── task_04_largest_of_three.py
│   ├── task_05_multiplication_table.py
│   ├── task_06_palindrome.py
│   ├── task_07_crud_list_dict.py
│   ├── task_08_marks_percentage_grades.py
│   ├── task_09_student_class.py
│   ├── task_10_inheritance_polymorphism.py
│   ├── task_11_file_handling.py
│   ├── task_12_exception_handling.py
│   ├── task_13_menu_driven_app.py
│   └── sample_data/
│       ├── students.json
│       └── students.txt
├── main project/
│   ├── main.py
│   ├── models.py
│   ├── services.py
│   ├── storage.py
│   ├── utils.py
│   ├── validators.py
│   └── data/
│       ├── students.json
│       └── activity.log
└── README.md
```

## Practical Tasks (`Ability task/`)

1. **`task_01_personal_info.py`** — Displays personal details using Python variables, core data types, and type casting.
2. **`task_02_operators.py`** — Performs arithmetic, comparison, and logical operations with input validation.
3. **`task_03_even_odd.py`** — Checks whether an entered integer is even or odd and positive, negative, or zero.
4. **`task_04_largest_of_three.py`** — Finds the largest among three numbers using nested conditional statements.
5. **`task_05_multiplication_table.py`** — Generates single or range multiplication tables using `for`, `while`, nested loops, `range()`, and `match-case`.
6. **`task_06_palindrome.py`** — Reverses a string manually, demonstrates string methods, and checks for palindromes.
7. **`task_07_crud_list_dict.py`** — Implements Create, Read, Update, and Delete operations on lists and dictionaries alongside comprehensions and set operations.
8. **`task_08_marks_percentage_grades.py`** — Uses functions with recursion, default/keyword arguments, and `lambda` sorting to compute totals, percentages, grades, and rankings.
9. **`task_09_student_class.py`** — Defines the `Student` class with `__init__`, class/instance variables, encapsulation (`__email` with `@property`), and methods.
10. **`task_10_inheritance_polymorphism.py`** — Demonstrates abstraction (`ABC`), inheritance (`Person` → `Student` → `Intern`, `Mentor`), method overriding, and polymorphism.
11. **`task_11_file_handling.py`** — Stores and retrieves student records using text files (`w`, `a`, `r`) and JSON files.
12. **`task_12_exception_handling.py`** — Demonstrates `try`/`except`/`else`/`finally` and a custom exception class for validating user input.
13. **`task_13_menu_driven_app.py`** — Interactive menu-driven task manager built with functions, loops, and `match-case`.

## Main Project: Student & Internship Management System (`main project/`)

A modular, menu-driven CLI application built exclusively with Python's standard library.

### Features

- **Student Registration** with regex validation (`ST###` ID, name, email, 10-digit phone, semester 1–8)
- **View All Students** using a custom `StudentIterator`, plus course filtering via a generator (`yield`)
- **Search Student by ID** displaying full profile, marks, attendance, and internship details
- **Update Student Information** with partial updates
- **Delete Student Record** with confirmation prompt
- **Internship Program Registration** with tuple-based program catalog, automatic end-date calculation (`datetime`), and set-based skill matching
- **Attendance Management** (Present/Absent/Late tracking by date, attendance percentage calculation, and `<75%` alert)
- **Marks & Performance Management** (recursive total calculation, percentage, `match-case` grade remarks, and `lambda`-ranked leaderboard)
- **Persistent File Storage** via JSON (`data/students.json`) and activity logging (`data/activity.log`)
- **System Dashboard & Analytics** powered by comprehensions and sets

### Topics Covered

- **Python Fundamentals:** Variables, data types, type casting, I/O, operators, indentation
- **Conditionals & Loops:** `if`/`elif`/`else`, nested `if`, logical/comparison conditions, `match-case`, `for`, `while`, nested loops, `break`, `continue`, `pass`, `range()`
- **Data Structures:** Strings, lists, tuples, sets & set operations, dictionaries, list/set/dict comprehensions
- **Functions:** Parameters, default & keyword arguments, return statements, lambdas, recursion, built-ins
- **OOP:** Classes, objects, `__init__`, class & instance variables, encapsulation, abstraction (`ABC`), inheritance, polymorphism, method overriding
- **Advanced Concepts:** Modules, imports, exception handling (`try`/`except`/`else`/`finally`), file handling (`r`/`w`/`a`), JSON, `datetime`, regular expressions (`re`), iterators & generators

## How to Run

### Run Python Practical Tasks

**Non-interactive tasks (run directly):**

```powershell
python "Ability task/task_01_personal_info.py"
python "Ability task/task_07_crud_list_dict.py"
python "Ability task/task_08_marks_percentage_grades.py"
python "Ability task/task_09_student_class.py"
python "Ability task/task_10_inheritance_polymorphism.py"
python "Ability task/task_11_file_handling.py"
```

**Interactive tasks (prompt for input in the terminal):**

```powershell
python "Ability task/task_02_operators.py"
python "Ability task/task_03_even_odd.py"
python "Ability task/task_04_largest_of_three.py"
python "Ability task/task_05_multiplication_table.py"
python "Ability task/task_06_palindrome.py"
python "Ability task/task_12_exception_handling.py"
python "Ability task/task_13_menu_driven_app.py"
```

### Run the Student & Internship Management System

```powershell
cd "main project"
python main.py
```

## Sample Output (Main Project Menu)

```text
======================================================
        STUDENT & INTERNSHIP MANAGEMENT SYSTEM
======================================================
 1. Register New Student
 2. View All Students
 3. Search Student by ID
 4. Update Student Information
 5. Delete Student Record
 6. Internship Program Registration
 7. Attendance Management
 8. Marks & Performance Management
 9. System Dashboard & Analytics
10. View Recent Activity Log
11. Save & Exit
======================================================
Enter your choice (1-11):
```

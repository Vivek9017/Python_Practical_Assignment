import re
from datetime import datetime


STUDENT_ID_PATTERN = re.compile(r"^ST\d{3,}$")
EMAIL_PATTERN = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")
PHONE_PATTERN = re.compile(r"^\d{10}$")
DATE_PATTERN = re.compile(r"^\d{4}-\d{2}-\d{2}$")
NAME_PATTERN = re.compile(r"^[A-Za-z][A-Za-z .'-]{1,49}$")


def validate_student_id(student_id):
    return bool(STUDENT_ID_PATTERN.match(student_id.strip().upper()))


def validate_name(name):
    return bool(NAME_PATTERN.match(name.strip()))


def validate_email(email):
    return bool(EMAIL_PATTERN.match(email.strip()))


def validate_phone(phone):
    return bool(PHONE_PATTERN.match(phone.strip()))


def validate_semester(semester):
    return isinstance(semester, int) and 1 <= semester <= 8


def validate_mark(score):
    return isinstance(score, (int, float)) and 0 <= score <= 100


def validate_date(date_text):
    if not DATE_PATTERN.match(date_text.strip()):
        return False
    try:
        datetime.strptime(date_text.strip(), "%Y-%m-%d")
        return True
    except ValueError:
        return False


def validate_attendance_status(status):
    return status.strip().upper() in {"P", "A", "L"}


def validate_non_empty(text):
    return bool(text and text.strip())

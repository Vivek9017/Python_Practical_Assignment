import json
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"
STUDENTS_FILE = DATA_DIR / "students.json"
LOG_FILE = DATA_DIR / "activity.log"


def ensure_storage():
    DATA_DIR.mkdir(parents=True, exist_ok=True)


def load_students_data():
    ensure_storage()
    if not STUDENTS_FILE.exists():
        return []
    try:
        with open(STUDENTS_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
            if not isinstance(data, list):
                return []
            return data
    except (json.JSONDecodeError, OSError) as err:
        print(f"Warning: Could not read students file ({err}). Starting with empty list.")
        return []


def save_students_data(records):
    ensure_storage()
    try:
        with open(STUDENTS_FILE, "w", encoding="utf-8") as file:
            json.dump(records, file, indent=4)
    except OSError as err:
        print(f"Error: Failed to save students file ({err}).")
        return False
    else:
        return True


def append_log(message):
    ensure_storage()
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    try:
        with open(LOG_FILE, "a", encoding="utf-8") as file:
            file.write(f"[{timestamp}] {message}\n")
    except OSError:
        pass


def read_recent_logs(limit=15):
    ensure_storage()
    if not LOG_FILE.exists():
        return []
    try:
        with open(LOG_FILE, "r", encoding="utf-8") as file:
            lines = [line.strip() for line in file if line.strip()]
            return lines[-limit:]
    except OSError:
        return []

"""CSV and JSON file storage helpers."""
import csv
import json
from pathlib import Path

DATA_DIR = Path(__file__).parent / "data"
ATTENDANCE_FILE = DATA_DIR / "attendance.csv"
STUDENTS_FILE = DATA_DIR / "students.json"
COURSES_FILE = DATA_DIR / "courses.json"

def load_json(path):
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)

def save_json(path, data):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

def append_attendance(record, path=ATTENDANCE_FILE):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    file_exists = Path(path).exists()
    with open(path, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["roll_number", "student_name", "section",
                                                  "course_code", "course_name", "date", "status"])
        if not file_exists:
            writer.writeheader()
        writer.writerow(record)

def read_attendance(path=ATTENDANCE_FILE):
    if not Path(path).exists():
        return []
    with open(path, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))

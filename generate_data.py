"""Create reproducible sample data (15 students x 3 courses x 8 dates)."""
from pathlib import Path
import csv, json, random
from datetime import date, timedelta

ROOT = Path(__file__).parent
DATA = ROOT / "data"
DATA.mkdir(exist_ok=True)
random.seed(101)

students = [
    {"roll_number": f"STU{100+i}", "name": name, "section": "D"}
    for i, name in enumerate([
        "Aarav Sharma", "Diya Verma", "Rohan Singh", "Ananya Gupta", "Kabir Kumar",
        "Meera Patel", "Arjun Das", "Isha Roy", "Vivaan Jain", "Sana Khan",
        "Reyansh Mehta", "Aditi Rao", "Krish Malhotra", "Tara Nair", "Dev Mishra"
    ])
]
courses = [
    {"course_code": "CSE101", "course_name": "Programming for Problem Solving"},
    {"course_code": "MAT101", "course_name": "Engineering Mathematics"},
    {"course_code": "PHY101", "course_name": "Engineering Physics"}
]
with open(DATA / "students.json", "w", encoding="utf-8") as f:
    json.dump(students, f, indent=4)
with open(DATA / "courses.json", "w", encoding="utf-8") as f:
    json.dump(courses, f, indent=4)

start = date(2026, 11, 2)
rows = []
for day in range(8):
    attendance_date = (start + timedelta(days=day)).isoformat()
    for student in students:
        for course in courses:
            status = "Present" if random.random() < random.uniform(0.70, 0.96) else "Absent"
            rows.append({
                "roll_number": student["roll_number"],
                "student_name": student["name"],
                "section": student["section"],
                "course_code": course["course_code"],
                "course_name": course["course_name"],
                "date": attendance_date,
                "status": status
            })

# Add a few intentional data-quality issues so Unit 4 cleaning can be demonstrated.
rows.extend([rows[0].copy(), rows[10].copy()])  # duplicate records
for index in [25, 81, 142]:
    rows[index]["status"] = ""  # missing status values

with open(DATA / "attendance.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    writer.writeheader()
    writer.writerows(rows)

print(f"Generated {len(rows)} raw attendance rows in data/attendance.csv")
print("Includes intentional duplicate and missing-status examples for data-cleaning demonstration.")

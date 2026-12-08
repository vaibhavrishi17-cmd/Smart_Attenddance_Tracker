"""Menu-driven Smart Attendance Tracker - CSE101 Capstone."""
from datetime import date
from models import Student, UGStudent, Course, AttendanceManager, InvalidRollNumberError
from storage import load_json, append_attendance, read_attendance, DATA_DIR, ATTENDANCE_FILE
from analysis import create_analysis

def recursive_present_count(records, index=0):
    """Recursively count Present entries in a list of (date, status) tuples."""
    if index >= len(records):
        return 0
    current = 1 if records[index][1] == "Present" else 0
    return current + recursive_present_count(records, index + 1)

def load_master_data():
    students = load_json(DATA_DIR / "students.json")
    courses = load_json(DATA_DIR / "courses.json")
    return students, courses

def show_students(students):
    print("\\n--- STUDENTS ---")
    for student in students:
        print(f"{student['roll_number']:<10} {student['name']:<20} Section {student['section']}")

def mark_attendance(students, courses):
    roll = input("Enter roll number: ").strip().upper()
    student_data = next((s for s in students if s["roll_number"] == roll), None)
    if student_data is None:
        raise InvalidRollNumberError("Roll number not found in student list.")
    print("Courses:", ", ".join(c["course_code"] for c in courses))
    course_code = input("Enter course code: ").strip().upper()
    course_data = next((c for c in courses if c["course_code"] == course_code), None)
    if course_data is None:
        print("Invalid course code.")
        return
    attendance_date = input("Date (YYYY-MM-DD, blank for today): ").strip() or date.today().isoformat()
    # Validate date input.
    date.fromisoformat(attendance_date)
    status = input("Status (P/A): ").strip().upper()
    if status not in {"P", "A"}:
        print("Invalid status. Enter P or A.")
        return
    record = {
        "roll_number": roll, "student_name": student_data["name"],
        "section": student_data["section"], "course_code": course_code,
        "course_name": course_data["course_name"], "date": attendance_date,
        "status": "Present" if status == "P" else "Absent"
    }
    append_attendance(record)
    print("Attendance saved successfully.")

def show_student_percentage():
    roll = input("Enter roll number: ").strip().upper()
    course = input("Enter course code: ").strip().upper()
    records = read_attendance()
    matching = [r for r in records if r["roll_number"].upper() == roll and r["course_code"].upper() == course]
    # Convert to tuples for the recursive function.
    tuples = [(r["date"], r["status"]) for r in matching]
    if not tuples:
        print("No records found for this student and course.")
        return
    present = recursive_present_count(tuples)
    percentage = (present / len(tuples)) * 100
    print(f"Attendance for {roll} in {course}: {percentage:.2f}% ({present}/{len(tuples)})")
    if percentage < 75:
        print("WARNING: This student is below the 75% attendance threshold.")

def show_defaulters():
    result = create_analysis()
    path = DATA_DIR / "defaulters.csv"
    import pandas as pd
    df = pd.read_csv(path)
    if df.empty:
        print("No defaulters found (below 75%).")
    else:
        print("\\n--- DEFAULTERS (below 75%) ---")
        print(df.to_string(index=False))

def run_analysis():
    result = create_analysis()
    print(f"Clean records analysed: {result['records']}")
    print(f"Average attendance: {result['mean']:.2f}%")
    print(f"Standard deviation: {result['std']:.2f}")
    print("Four charts and the insights text file have been generated.")
    print("Open the charts folder and attendance_insights.txt.")

def main():
    try:
        students, courses = load_master_data()
    except FileNotFoundError:
        print("Sample files not found. First run: python generate_data.py")
        return

    # Demonstrate inheritance and polymorphism.
    sample_student = UGStudent(students[0]["roll_number"], students[0]["name"], students[0]["section"])
    print(sample_student.profile_label())

    while True:
        print("\\n========== SMART ATTENDANCE TRACKER ==========")
        print("1. View students")
        print("2. Mark attendance")
        print("3. Check student attendance percentage")
        print("4. Show defaulters (below 75%)")
        print("5. Run data analysis and create charts")
        print("6. Sort students alphabetically")
        print("0. Exit")
        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                show_students(students)
            elif choice == "2":
                mark_attendance(students, courses)
            elif choice == "3":
                show_student_percentage()
            elif choice == "4":
                show_defaulters()
            elif choice == "5":
                run_analysis()
            elif choice == "6":
                sorted_students = sorted(students, key=lambda s: s["name"].lower())
                for student in sorted_students:
                    print(f"{student['name']} - {student['roll_number']}")
            elif choice == "0":
                print("Thank you for using Smart Attendance Tracker.")
                break
            else:
                print("Invalid choice. Please select 0 to 6.")
                continue
        except (InvalidRollNumberError, ValueError) as error:
            print(f"Input error: {error}")
        except Exception as error:
            print(f"Unexpected error: {error}")

if __name__ == "__main__":
    main()

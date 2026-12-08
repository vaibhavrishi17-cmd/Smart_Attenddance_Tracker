# Smart Attendance Tracker — CSE101 Capstone Mini-Project

**Course:** Programming for Problem Solving Using Python (CSE101)  
**Student:** Vaibhav Sharma  
**Branch/Section:** CSE Core, Section D  
**University:** K.R. Mangalam University  
**Project:** Smart Attendance Tracker

## 1. Project overview
A menu-driven Python application to maintain student attendance, calculate attendance percentages, identify students below the 75% threshold, store records in CSV/JSON, and analyse attendance using Pandas, NumPy and Matplotlib.

> The included records are synthetic sample data created for academic demonstration. They are not official college attendance records.

## 2. Features
- View students and courses.
- Mark Present/Absent attendance.
- Save new records to `data/attendance.csv`.
- Calculate a student's attendance percentage.
- Identify defaulters below 75%.
- Clean attendance data and create four charts.
- Generate CSV summaries and `attendance_insights.txt`.

## 3. Folder structure
```text
Smart_Attendance_Tracker_CSE101/
├── main.py
├── models.py
├── storage.py
├── analysis.py
├── generate_data.py
├── requirements.txt
├── README.md
├── data/
│   ├── students.json
│   ├── courses.json
│   ├── attendance.csv
│   ├── student_attendance_summary.csv
│   ├── course_attendance_summary.csv
│   └── defaulters.csv
├── charts/
│   ├── attendance_by_course.png
│   ├── daily_attendance_trend.png
│   ├── attendance_distribution.png
│   └── attendance_histogram.png
├── report/
│   └── CSE101_Capstone_Report.pdf
└── docs/
    ├── flowchart.mmd
    └── class_diagram.mmd
```

## 4. Setup on Windows / VS Code
1. Extract the ZIP file.
2. Open the extracted folder in VS Code.
3. Open Terminal → New Terminal.
4. Check Python: `python --version`
5. Install libraries: `python -m pip install -r requirements.txt`
6. Generate sample data (optional; included data is already provided): `python generate_data.py`
7. Run analysis once: `python analysis.py`
8. Start the application: `python main.py`

If `python` does not work on your computer, try `py` instead.

## 5. How to demonstrate
1. Select option 1 to display the students.
2. Select option 3 and enter a roll number such as `STU100`, then course `CSE101`.
3. Select option 4 to show students below 75%.
4. Select option 5 to generate the charts and insights.
5. Select option 6 to demonstrate sorting.
6. Select option 2 to add a new attendance record.
7. Select option 0 to exit.

## 6. Unit-wise concept mapping

| Unit | Required concept | Where it appears |
|---|---|---|
| 1 | while, if-elif, break, continue | `main.py` menu loop |
| 1 | input validation and type/date conversion | `main.py`, `models.py` |
| 1 | f-strings | output messages in `main.py` |
| 1 | flowchart/dry run | `docs/flowchart.mmd`, report |
| 2 | functions | all Python modules |
| 2 | list | student list and attendance rows |
| 2 | tuple | recursive attendance entries |
| 2 | set | unique course/status concepts; see note below |
| 2 | dictionary | JSON objects and `AttendanceManager.records` |
| 2 | recursion | `recursive_present_count()` |
| 2 | list comprehension | filtering/creating lists in `main.py` and `analysis.py` |
| 2 | coding pattern | frequency counting with Pandas `value_counts()` |
| 3 | classes and constructors | `Student`, `UGStudent`, `Course`, `AttendanceManager` |
| 3 | encapsulation | private attributes and properties in model classes |
| 3 | inheritance/polymorphism | `UGStudent` overrides `profile_label()` |
| 3 | CSV/JSON | `storage.py`, `data/` |
| 3 | custom exception | `InvalidRollNumberError` |
| 3 | lambda sort key | `sorted(..., key=lambda s: ...)` in `main.py` |
| 4 | Pandas cleaning/filtering/grouping | `analysis.py` |
| 4 | NumPy statistics | mean, standard deviation, median |
| 4 | Matplotlib charts | four PNG charts in `charts/` |
| 4 | insights text file | `attendance_insights.txt` |

**Set demonstration:** `AttendanceManager` stores each student-course key as a tuple. To explicitly demonstrate a set in your viva, you can run `unique_courses = {row["course_code"] for row in read_attendance()}` in Python; this produces the unique course-code set. See `docs/UNIT_CONCEPT_DEMOS.md`.

## 7. Data dictionary
- `roll_number`: unique student identifier.
- `student_name`: student name.
- `section`: section label.
- `course_code`: course identifier.
- `course_name`: course title.
- `date`: attendance date in YYYY-MM-DD format.
- `status`: Present or Absent.

## 8. Limitations and future scope
This is a command-line academic prototype. It does not use biometric verification, user login, a database server or official college records. Future improvements could include a graphical interface, authentication, database integration and exportable monthly reports.

## 9. Academic integrity note
Understand the modules and practise the demo before submission. Replace or confirm student/course details and sample-data dates if your instructor has specified a different format. Be prepared to explain every concept listed in the unit mapping.

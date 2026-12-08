"""Classes used by the Smart Attendance Tracker."""

class InvalidRollNumberError(Exception):
    """Raised when a roll number is missing or has an invalid format."""


class Student:
    def __init__(self, roll_number, name, section):
        roll_number = str(roll_number).strip().upper()
        if not roll_number or not roll_number.replace("-", "").isalnum():
            raise InvalidRollNumberError("Roll number must contain letters/numbers (hyphens allowed).")
        self.__roll_number = roll_number
        self.__name = str(name).strip()
        self.__section = str(section).strip()

    @property
    def roll_number(self):
        return self.__roll_number

    @property
    def name(self):
        return self.__name

    @property
    def section(self):
        return self.__section

    def profile_label(self):
        return f"Student: {self.name}"


class UGStudent(Student):
    """Undergraduate student; overrides profile_label to demonstrate polymorphism."""
    def profile_label(self):
        return f"Undergraduate: {self.name} ({self.section})"


class Course:
    def __init__(self, course_code, course_name):
        self.__course_code = str(course_code).strip().upper()
        self.__course_name = str(course_name).strip()

    @property
    def course_code(self):
        return self.__course_code

    @property
    def course_name(self):
        return self.__course_name

    def __str__(self):
        return f"{self.course_code} - {self.course_name}"


class AttendanceManager:
    """Keeps attendance records as a dictionary of lists."""
    def __init__(self):
        self.records = {}  # key: (roll_number, course_code), value: list of (date, status)

    def mark_attendance(self, roll_number, course_code, attendance_date, status):
        status = str(status).strip().title()
        if status not in {"Present", "Absent"}:
            raise ValueError("Status must be Present or Absent.")
        key = (str(roll_number).strip().upper(), str(course_code).strip().upper())
        self.records.setdefault(key, []).append((str(attendance_date), status))

    def attendance_percentage(self, roll_number, course_code):
        key = (str(roll_number).strip().upper(), str(course_code).strip().upper())
        entries = self.records.get(key, [])
        if not entries:
            return 0.0
        present = sum(1 for _, status in entries if status == "Present")
        return (present / len(entries)) * 100

    def defaulters(self, threshold=75):
        result = []
        for (roll, course), entries in self.records.items():
            if entries and self.attendance_percentage(roll, course) < threshold:
                result.append((roll, course, round(self.attendance_percentage(roll, course), 2)))
        return result

"""Pandas, NumPy and Matplotlib analysis for attendance records."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).parent
DATA_FILE = ROOT / "data" / "attendance.csv"
CHART_DIR = ROOT / "charts"
INSIGHTS_FILE = ROOT / "attendance_insights.txt"

def load_and_clean_data(path=DATA_FILE):
    df = pd.read_csv(path)
    # Convert blank status values to missing values, then fill them as Absent.
    df["status"] = df["status"].replace("", np.nan)
    df["status"] = df["status"].fillna("Absent")
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df = df.dropna(subset=["roll_number", "course_code", "date"])
    df["status"] = df["status"].str.strip().str.title()
    df = df[df["status"].isin(["Present", "Absent"])]
    # A student can have only one attendance status per course on a date.
    df = df.drop_duplicates(subset=["roll_number", "course_code", "date"])
    return df

def create_analysis(path=DATA_FILE):
    CHART_DIR.mkdir(exist_ok=True)
    df = load_and_clean_data(path)
    if df.empty:
        raise ValueError("No valid attendance records found.")

    df["is_present"] = (df["status"] == "Present").astype(int)
    course_summary = (df.groupby(["course_code", "course_name"])["is_present"]
                        .mean().mul(100).reset_index(name="attendance_percentage"))
    student_summary = (df.groupby(["roll_number", "student_name", "course_code"])["is_present"]
                         .mean().mul(100).reset_index(name="attendance_percentage"))
    daily_summary = (df.groupby("date")["is_present"].mean().mul(100).reset_index(name="attendance_percentage"))
    status_counts = df["status"].value_counts()

    values = student_summary["attendance_percentage"].to_numpy()
    mean_attendance = float(np.mean(values))
    std_attendance = float(np.std(values))
    median_attendance = float(np.median(values))
    defaulters = student_summary[student_summary["attendance_percentage"] < 75].sort_values(
        "attendance_percentage", key=lambda s: s
    )

    # Chart 1: attendance percentage by course.
    plt.figure(figsize=(8, 5))
    plt.bar(course_summary["course_code"], course_summary["attendance_percentage"])
    plt.title("Average Attendance by Course")
    plt.xlabel("Course")
    plt.ylabel("Attendance (%)")
    plt.ylim(0, 100)
    plt.tight_layout()
    plt.savefig(CHART_DIR / "attendance_by_course.png", dpi=150)
    plt.close()

    # Chart 2: day-wise attendance trend.
    plt.figure(figsize=(8, 5))
    plt.plot(daily_summary["date"], daily_summary["attendance_percentage"], marker="o")
    plt.title("Day-wise Attendance Trend")
    plt.xlabel("Date")
    plt.ylabel("Attendance (%)")
    plt.ylim(0, 100)
    plt.xticks(rotation=35)
    plt.tight_layout()
    plt.savefig(CHART_DIR / "daily_attendance_trend.png", dpi=150)
    plt.close()

    # Chart 3: present/absent distribution.
    plt.figure(figsize=(6, 5))
    plt.pie(status_counts.values, labels=status_counts.index, autopct="%1.1f%%", startangle=90)
    plt.title("Present vs Absent Distribution")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "attendance_distribution.png", dpi=150)
    plt.close()

    # Chart 4: individual student/course attendance distribution.
    plt.figure(figsize=(8, 5))
    plt.hist(values, bins=10, edgecolor="black")
    plt.title("Distribution of Student Attendance Percentages")
    plt.xlabel("Attendance (%)")
    plt.ylabel("Number of student-course combinations")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "attendance_histogram.png", dpi=150)
    plt.close()

    top_course = course_summary.sort_values("attendance_percentage", ascending=False).iloc[0]
    lowest_course = course_summary.sort_values("attendance_percentage").iloc[0]
    lines = [
        "SMART ATTENDANCE TRACKER - INSIGHTS SUMMARY",
        "=" * 48,
        f"Valid records after cleaning: {len(df)}",
        f"Average student-course attendance: {mean_attendance:.2f}%",
        f"Median attendance: {median_attendance:.2f}%",
        f"Standard deviation: {std_attendance:.2f} percentage points",
        f"Highest-attendance course: {top_course['course_code']} ({top_course['attendance_percentage']:.2f}%)",
        f"Lowest-attendance course: {lowest_course['course_code']} ({lowest_course['attendance_percentage']:.2f}%)",
        f"Student-course combinations below 75%: {len(defaulters)}",
        "Defaulters are listed in defaulters.csv.",
        "Note: This is generated sample data for academic demonstration, not official college attendance."
    ]
    INSIGHTS_FILE.write_text("\\n".join(lines), encoding="utf-8")
    student_summary.to_csv(ROOT / "data" / "student_attendance_summary.csv", index=False)
    course_summary.to_csv(ROOT / "data" / "course_attendance_summary.csv", index=False)
    defaulters.to_csv(ROOT / "data" / "defaulters.csv", index=False)
    return {
        "records": len(df), "mean": mean_attendance, "std": std_attendance,
        "median": median_attendance, "defaulters": len(defaulters),
        "course_summary": course_summary, "student_summary": student_summary
    }

if __name__ == "__main__":
    result = create_analysis()
    print(f"Analysis completed. Average attendance: {result['mean']:.2f}%")
    print(f"Charts saved in: {CHART_DIR}")
    print(f"Insights saved in: {INSIGHTS_FILE}")

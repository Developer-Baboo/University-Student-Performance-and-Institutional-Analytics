import pandas as pd

# 1. Load data
df = pd.read_csv("students_raw.csv")
print("Original records:", len(df))

# 2. Data quality checks
print("\nMissing values:\n", df.isnull().sum())
print("\nDuplicate rows:", df.duplicated().sum())

# 3. Clean data
df = df.drop_duplicates()
df["department"] = df["department"].replace({
    "Business Admin": "Business Administration"
})
df["marks"] = pd.to_numeric(df["marks"], errors="coerce")
df["marks"] = df["marks"].fillna(df["marks"].median())

# 4. Validate data
df = df[df["marks"].between(0, 100)]
df = df[df["semester"].between(1, 8)]
df["result"] = df["marks"].apply(
    lambda mark: "Pass" if mark >= 50 else "Fail"
)

# 5. Key institutional indicators
total_students = df["student_id"].nunique()
average_marks = df["marks"].mean()
passed = (df["result"] == "Pass").sum()
failed = (df["result"] == "Fail").sum()
pass_rate = (passed / len(df)) * 100

print("\n--- UNIVERSITY SUMMARY ---")
print("Total students:", total_students)
print("Average marks:", round(average_marks, 2))
print("Passed:", passed)
print("Failed:", failed)
print("Pass percentage:", round(pass_rate, 2), "%")

# 6. Department-wise analysis
department_report = df.groupby("department").agg(
    total_students=("student_id", "nunique"),
    average_marks=("marks", "mean"),
    passed=("result", lambda x: (x == "Pass").sum()),
    failed=("result", lambda x: (x == "Fail").sum())
).reset_index()

department_report["pass_percentage"] = (
    department_report["passed"] /
    (department_report["passed"] + department_report["failed"]) * 100
).round(2)

print("\n--- DEPARTMENT REPORT ---")
print(department_report.round(2).to_string(index=False))

# 7. Semester-wise analysis
semester_report = df.groupby("semester").agg(
    total_students=("student_id", "nunique"),
    average_marks=("marks", "mean")
).reset_index()

print("\n--- SEMESTER REPORT ---")
print(semester_report.round(2).to_string(index=False))

# 8. Identify students who may need academic support
at_risk = df[df["marks"] < 50][
    ["student_id", "student_name", "department", "semester", "marks"]
]
print("\n--- STUDENTS NEEDING ACADEMIC SUPPORT ---")
print(at_risk.to_string(index=False))

# 9. Export clean data and reports
df.to_csv("cleaned_students.csv", index=False)
department_report.to_csv("department_report.csv", index=False)
semester_report.to_csv("semester_report.csv", index=False)
at_risk.to_csv("academic_support_list.csv", index=False)

print("\nAnalysis complete. Output CSV files have been created.")

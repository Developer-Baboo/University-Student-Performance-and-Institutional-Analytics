# University Student Performance & Institutional Analytics

## Project purpose
A beginner-friendly, fictional university analytics project. It demonstrates data cleaning,
validation, descriptive analysis, and institutional reporting using Python and pandas.

## Files
- `students_raw.csv`: fictional raw student records, deliberately containing a duplicate,
  a missing mark, and an inconsistent department label.
- `analysis.py`: cleans the data, calculates key indicators, and exports reports.
- `analysis_queries.sql`: example MySQL queries for institutional reporting.
- `requirements.txt`: Python dependency.

## Run the project
1. Install Python 3.
2. Open a terminal in this project folder.
3. Install dependencies:
   `pip install -r requirements.txt`
4. Run:
   `python analysis.py`

The script creates:
- `cleaned_students.csv`
- `department_report.csv`
- `semester_report.csv`
- `academic_support_list.csv`

## Business rules used in this demo
- A pass is defined as marks >= 50.
- Marks are expected to be between 0 and 100.
- Missing marks are filled with the dataset median for demonstration.
- Duplicate rows are removed.
- "Business Admin" is standardized to "Business Administration".

These rules are illustrative only. A real university must confirm its grading,
data-cleaning, cohort, and reporting definitions with the responsible department.

## Interview explanation
"I built a small university student performance analysis project using fictional data.
I first checked missing values and duplicate records, standardized department names,
and validated marks. Then I used pandas groupby and aggregation to calculate total
students, average marks, department-wise pass percentages, and semester-wise performance.
I also identified students below the pass threshold for academic support and exported
cleaned data and reports. In a real institution, I would confirm the definitions and
validate the results with the data owners before publishing."

## Important limitation
This is a demonstration project with synthetic data, not a real university dataset,
official institutional report, or production-ready student information system.

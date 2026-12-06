# =====================================================
# PROJECT: WORKFORCE INSIGHTS
# HR ANALYTICS AND EMPLOYEE ATTRITION
# =====================================================

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# -----------------------------------------------------
# 1. LOAD DATASET
# -----------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR.parent / "Dataset" / "Cleaned" / "HR_Employee_Attrition_Cleaned.csv"

REPORT_DIR = BASE_DIR.parent / "Reports"
REPORT_DIR.mkdir(exist_ok=True)

df = pd.read_csv(DATA_PATH)

print("\n========== DATASET OVERVIEW ==========")

print("Dataset Shape:", df.shape)
print("\nFirst Five Records:")
print(df.head())

print("\nDataset Information:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum().sum())

print("\nDuplicate Records:", df.duplicated().sum())


# -----------------------------------------------------
# 2. OVERALL HR METRICS
# -----------------------------------------------------

total_employees = len(df)
employees_left = (df["Attrition"] == "Yes").sum()
employees_stayed = (df["Attrition"] == "No").sum()

attrition_rate = (employees_left / total_employees) * 100

print("\n========== OVERALL HR METRICS ==========")

print("Total Employees:", total_employees)
print("Employees Left:", employees_left)
print("Employees Stayed:", employees_stayed)
print("Attrition Rate:", round(attrition_rate, 2), "%")
print("Average Monthly Income:", round(df["MonthlyIncome"].mean(), 2))


# -----------------------------------------------------
# 3. DEPARTMENT-WISE ATTRITION
# -----------------------------------------------------

department_analysis = df.groupby("Department").agg(
    Total_Employees=("EmployeeNumber", "count"),
    Employees_Left=("Attrition", lambda x: (x == "Yes").sum())
)

department_analysis["Attrition_Rate"] = (
    department_analysis["Employees_Left"]
    / department_analysis["Total_Employees"] * 100
).round(2)

print("\n========== DEPARTMENT ANALYSIS ==========")
print(department_analysis)

department_analysis.to_csv(
    REPORT_DIR / "Department_Attrition.csv"
)


# -----------------------------------------------------
# 4. JOB ROLE ANALYSIS
# -----------------------------------------------------

job_role_analysis = df.groupby("JobRole").agg(
    Total_Employees=("EmployeeNumber", "count"),
    Employees_Left=("Attrition", lambda x: (x == "Yes").sum())
)

job_role_analysis["Attrition_Rate"] = (
    job_role_analysis["Employees_Left"]
    / job_role_analysis["Total_Employees"] * 100
).round(2)

print("\n========== JOB ROLE ANALYSIS ==========")
print(job_role_analysis)

job_role_analysis.to_csv(
    REPORT_DIR / "JobRole_Attrition.csv"
)


# -----------------------------------------------------
# 5. AGE GROUP ANALYSIS
# -----------------------------------------------------

df["Age_Group"] = pd.cut(
    df["Age"],
    bins=[0, 24, 34, 44, 54, 100],
    labels=["Under 25", "25-34", "35-44", "45-54", "55 and Above"]
)

age_analysis = df.groupby("Age_Group", observed=False).agg(
    Total_Employees=("EmployeeNumber", "count"),
    Employees_Left=("Attrition", lambda x: (x == "Yes").sum())
)

print("\n========== AGE GROUP ANALYSIS ==========")
print(age_analysis)

age_analysis.to_csv(
    REPORT_DIR / "Age_Group_Analysis.csv"
)


# -----------------------------------------------------
# 6. OVERTIME ANALYSIS
# -----------------------------------------------------

overtime_analysis = df.groupby("OverTime").agg(
    Total_Employees=("EmployeeNumber", "count"),
    Employees_Left=("Attrition", lambda x: (x == "Yes").sum())
)

overtime_analysis["Attrition_Rate"] = (
    overtime_analysis["Employees_Left"]
    / overtime_analysis["Total_Employees"] * 100
).round(2)

print("\n========== OVERTIME ANALYSIS ==========")
print(overtime_analysis)

overtime_analysis.to_csv(
    REPORT_DIR / "Overtime_Analysis.csv"
)


# -----------------------------------------------------
# 7. MONTHLY INCOME ANALYSIS
# -----------------------------------------------------

income_analysis = df.groupby("Attrition")["MonthlyIncome"].mean()

print("\n========== MONTHLY INCOME ANALYSIS ==========")
print(income_analysis.round(2))


# -----------------------------------------------------
# 8. JOB SATISFACTION ANALYSIS
# -----------------------------------------------------

satisfaction_analysis = df.groupby("JobSatisfaction").agg(
    Total_Employees=("EmployeeNumber", "count"),
    Employees_Left=("Attrition", lambda x: (x == "Yes").sum())
)

print("\n========== JOB SATISFACTION ANALYSIS ==========")
print(satisfaction_analysis)

satisfaction_analysis.to_csv(
    REPORT_DIR / "Job_Satisfaction_Analysis.csv"
)


# -----------------------------------------------------
# 9. VISUALIZATION 1: ATTRITION DISTRIBUTION
# -----------------------------------------------------

plt.figure(figsize=(7, 5))

df["Attrition"].value_counts().plot(
    kind="bar",
    title="Employee Attrition Distribution"
)

plt.xlabel("Attrition")
plt.ylabel("Number of Employees")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(REPORT_DIR / "Attrition_Distribution.png")
plt.show()


# -----------------------------------------------------
# 10. VISUALIZATION 2: DEPARTMENT ATTRITION
# -----------------------------------------------------

plt.figure(figsize=(8, 5))

department_analysis["Attrition_Rate"].plot(
    kind="bar",
    title="Department-wise Attrition Rate"
)

plt.xlabel("Department")
plt.ylabel("Attrition Rate (%)")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(REPORT_DIR / "Department_Attrition.png")
plt.show()


# -----------------------------------------------------
# 11. VISUALIZATION 3: AGE GROUP ATTRITION
# -----------------------------------------------------

plt.figure(figsize=(8, 5))

age_analysis["Employees_Left"].plot(
    kind="bar",
    title="Employee Attrition by Age Group"
)

plt.xlabel("Age Group")
plt.ylabel("Employees Left")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(REPORT_DIR / "Age_Group_Attrition.png")
plt.show()


# -----------------------------------------------------
# 12. VISUALIZATION 4: OVERTIME ATTRITION
# -----------------------------------------------------

plt.figure(figsize=(7, 5))

overtime_analysis["Attrition_Rate"].plot(
    kind="bar",
    title="Overtime vs Attrition Rate"
)

plt.xlabel("Overtime")
plt.ylabel("Attrition Rate (%)")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(REPORT_DIR / "Overtime_Attrition.png")
plt.show()


# -----------------------------------------------------
# 13. VISUALIZATION 5: MONTHLY INCOME
# -----------------------------------------------------

plt.figure(figsize=(7, 5))

income_analysis.plot(
    kind="bar",
    title="Average Monthly Income by Attrition"
)

plt.xlabel("Attrition")
plt.ylabel("Average Monthly Income")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(REPORT_DIR / "Income_Analysis.png")
plt.show()


print("\n========== PYTHON ANALYSIS COMPLETED ==========")
print("All analysis reports and charts saved successfully.")
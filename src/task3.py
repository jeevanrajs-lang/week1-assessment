
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

marks = np.array([
[70, 80, 90],
[60, 70, 80],
[85, 75, 95],
[50, 60, 70]
])

print("Marks:")
print(marks)

print("Shape:", marks.shape)

print("Student averages:", marks.mean(axis=1))

print("Subject averages:", marks.mean(axis=0))

print("After 5 grace marks:")
print(marks + 5)


weights = np.array([0.3, 0.3, 0.4])
print("Weighted scores:", np.dot(marks, weights))


print("\n--- PANDAS BASICS ---")

df = pd.read_csv("data/employees.csv")

df.info()

print("\nDescription:")
print(df.describe())

print("\nLOC:")
print(df.loc[df["city"] == "Chennai", "name"])

print("\nILOC:")
print(df.iloc[0:3, 1:3])

print("\nSalary above 50000:")
print(df[df["salary"] > 50000])

print("\n--- DATA CLEANING ---")

df = pd.read_csv("data/employees_dirty.csv")

print("Missing values:")
print(df.isna().sum())

print("Duplicates:", df.duplicated().sum())

df = df.drop_duplicates()

df["salary"] = df["salary"].fillna(df["salary"].median())

df["salary"] = df["salary"].astype(int)
df["id"] = df["id"].astype(int)

print("\nCleaned data:")
print(df)

print("Rows after cleaning:", len(df))

print("\n--- DEPARTMENT SUMMARY ---")

summary = df.groupby("department").agg(
headcount=("id", "count"),
average_salary=("salary", "mean"),
maximum_salary=("salary", "max")
)

print(summary)

departments = pd.read_csv("data/departments.csv")

inner = pd.merge(df, departments, on="department", how="inner")
print("\nInner join:")
print(inner)

left = pd.merge(df, departments, on="department", how="left")
print("\nLeft join:")
print(left)

outer = pd.merge(df, departments, on="department", how="outer")
print("\nOuter join:")
print(outer)

no_employees = outer[outer["id"].isna()]

print("\nDepartment with no employees:")
print(no_employees["department"].tolist())


print("\n--- MATPLOTLIB CHARTS ---")

plt.figure(figsize=(8, 5))
plt.bar(summary.index, summary["headcount"],
color="steelblue", label="Employees")
plt.title("Employee Count by Department")
plt.xlabel("Department")
plt.ylabel("Number of Employees")
plt.legend()
plt.tight_layout()
plt.savefig("reports/bar_chart.png", dpi=150)
plt.close()

print("Bar chart: IT has the highest headcount.")


plt.figure(figsize=(8, 5))
plt.hist(df["salary"], bins=5, color="steelblue",
edgecolor="black", label="Salary")
plt.title("Employee Salary Distribution")
plt.xlabel("Salary (INR)")
plt.ylabel("Number of Employees")
plt.legend()
plt.tight_layout()
plt.savefig("reports/histogram.png", dpi=150)
plt.close()

print("Histogram: Most salaries are between 54000 and 78000.")


plt.figure(figsize=(8, 5))
plt.scatter(df["id"], df["salary"],
color="steelblue", label="Employees")
plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary (INR)")
plt.legend()
plt.tight_layout()
plt.savefig("reports/scatter_chart.png", dpi=150)
plt.close()

print("Scatter plot: Employee ID 5 has the highest salary.")


sorted_salary = df["salary"].sort_values().reset_index(drop=True)

plt.figure(figsize=(8, 5))
plt.plot(range(1, len(sorted_salary) + 1),
sorted_salary, marker="o",
color="steelblue", label="Salary")
plt.title("Sorted Employee Salaries")
plt.xlabel("Employee Salary Rank")
plt.ylabel("Salary (INR)")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("reports/line_chart.png", dpi=150)
plt.close()

print("Line chart: Salaries range from 30000 to 90000.")

print("\nAll four charts saved successfully.")
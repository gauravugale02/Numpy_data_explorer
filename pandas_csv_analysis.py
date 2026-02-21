"""
=============================================================
  PROJECT 2 : Pandas CSV Reader & Basic Analysis
  Data Science Week 1
=============================================================
  This script shows how to read a CSV file into a Pandas
  DataFrame, explore the data, compute statistics, filter
  rows, and save results — all with simple explanations.
=============================================================
"""

import pandas as pd
import os

script_dir = os.path.dirname(os.path.abspath(__file__))

# ── helper to print section headers ─────────────────────────
def section(title):
    print(f"\n{'='*60}")
    print(f"  {title}")
    print(f"{'='*60}")


# ─────────────────────────────────────────────────────────────
# 1.  READ THE CSV FILE
# ─────────────────────────────────────────────────────────────
section("1. Reading the CSV File")

csv_path = os.path.join(script_dir, "sample_data.csv")
df = pd.read_csv(csv_path)
print(f"Loaded {len(df)} rows from sample_data.csv\n")


# ─────────────────────────────────────────────────────────────
# 2.  INSPECT THE DATA
# ─────────────────────────────────────────────────────────────
section("2. Quick Look at the Data")

print("--- First 5 rows ---")
print(df.head())

print("\n--- Last 5 rows ---")
print(df.tail())

print(f"\nShape (rows, cols)  : {df.shape}")

print("\n--- Column Data Types ---")
print(df.dtypes)

print("\n--- Info ---")
df.info()


# ─────────────────────────────────────────────────────────────
# 3.  SUMMARY STATISTICS
# ─────────────────────────────────────────────────────────────
section("3. Summary Statistics")

print("--- describe() — quick overview of numeric columns ---")
print(df.describe())

# Individual stats for the Salary column
print(f"\nSalary — Mean   : {df['Salary'].mean():.2f}")
print(f"Salary — Median : {df['Salary'].median():.2f}")
print(f"Salary — Min    : {df['Salary'].min()}")
print(f"Salary — Max    : {df['Salary'].max()}")
print(f"Salary — Std    : {df['Salary'].std():.2f}")
print(f"Salary — Count  : {df['Salary'].count()}")

# Individual stats for Age
print(f"\nAge — Mean      : {df['Age'].mean():.2f}")
print(f"Age — Median    : {df['Age'].median():.2f}")
print(f"Age — Min       : {df['Age'].min()}")
print(f"Age — Max       : {df['Age'].max()}")

# Value counts — how many people per department?
print("\n--- Employees per Department ---")
print(df['Department'].value_counts())

# How many people per city?
print("\n--- Employees per City ---")
print(df['City'].value_counts())


# ─────────────────────────────────────────────────────────────
# 4.  FILTERING & SELECTING
# ─────────────────────────────────────────────────────────────
section("4. Filtering & Selecting")

# Filter: employees with salary above 60,000
high_salary = df[df['Salary'] > 60000]
print(f"Employees earning > ₹60,000: {len(high_salary)}")
print(high_salary[['Name', 'Salary', 'Department']].to_string(index=False))

# Select specific columns
print("\n--- Just Name and City ---")
print(df[['Name', 'City']].head(5).to_string(index=False))

# Using iloc (integer-based location)
print("\n--- iloc: rows 2-4, columns 0-2 ---")
print(df.iloc[2:5, 0:3])

# Using loc (label-based location)
print("\n--- loc: rows 0-4, specific columns ---")
print(df.loc[0:4, ['Name', 'Department', 'Salary']])

# GroupBy — average salary per department
print("\n--- Average Salary by Department ---")
dept_avg = df.groupby('Department')['Salary'].mean().sort_values(ascending=False)
print(dept_avg.round(2).to_string())

# GroupBy — average salary per city
print("\n--- Average Salary by City ---")
city_avg = df.groupby('City')['Salary'].mean().sort_values(ascending=False)
print(city_avg.round(2).to_string())


# ─────────────────────────────────────────────────────────────
# 5.  SAVE FILTERED RESULTS
# ─────────────────────────────────────────────────────────────
section("5. Saving Filtered Results")

# Save high-salary employees to CSV
csv_out = os.path.join(script_dir, "filtered_output.csv")
high_salary.to_csv(csv_out, index=False)
print(f"Saved {len(high_salary)} rows to filtered_output.csv  ✓")

# Save to Excel too
try:
    xlsx_out = os.path.join(script_dir, "filtered_output.xlsx")
    high_salary.to_excel(xlsx_out, index=False)
    print(f"Saved {len(high_salary)} rows to filtered_output.xlsx ✓")
except ImportError:
    print("(openpyxl not installed — skipping Excel export)")

print("\n✅ Project 2 complete!\n")

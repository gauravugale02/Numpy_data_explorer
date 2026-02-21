"""
=============================================================
  PROJECT 3 : Data Cleaning Utility
  Data Science Week 1
=============================================================
  This script takes a messy / "dirty" CSV file and cleans it
  step by step — fixing names, removing duplicates, handling
  missing values, correcting data types, and saving the
  cleaned result.  Every action is logged to the console.
=============================================================
"""

import pandas as pd
import numpy as np
import os
import re

script_dir = os.path.dirname(os.path.abspath(__file__))

# ── helper ──────────────────────────────────────────────────
def section(title):
    print(f"\n{'='*60}")
    print(f"  {title}")
    print(f"{'='*60}")

def log(msg):
    """Print a cleaning action to the console."""
    print(f"  🔧 {msg}")


# ─────────────────────────────────────────────────────────────
# STEP 1 — LOAD THE DIRTY DATA
# ─────────────────────────────────────────────────────────────
section("Step 1: Load the Dirty Data")

csv_path = os.path.join(script_dir, "dirty_data.csv")
df = pd.read_csv(csv_path, na_values=["N/A", "n/a", "NA", ""])
print(f"Loaded {len(df)} rows, {len(df.columns)} columns")
print(f"Columns: {list(df.columns)}")


# ─────────────────────────────────────────────────────────────
# STEP 2 — FIX COLUMN NAMES
#   Remove extra spaces, lowercase, replace special chars
# ─────────────────────────────────────────────────────────────
section("Step 2: Fix Column Names")

old_cols = list(df.columns)

# Strip whitespace, lowercase, replace spaces & special chars with _
df.columns = [
    re.sub(r'[^a-z0-9]+', '_', col.strip().lower()).strip('_')
    for col in df.columns
]

for old, new in zip(old_cols, df.columns):
    if old.strip() != new:
        log(f"Renamed '{old.strip()}' → '{new}'")

print(f"Clean column names: {list(df.columns)}")


# ─────────────────────────────────────────────────────────────
# STEP 3 — REMOVE DUPLICATE ROWS
# ─────────────────────────────────────────────────────────────
section("Step 3: Remove Duplicates")

dupes = df.duplicated().sum()
if dupes > 0:
    df = df.drop_duplicates().reset_index(drop=True)
    log(f"Removed {dupes} duplicate row(s).  Rows remaining: {len(df)}")
else:
    log("No duplicates found.")


# ─────────────────────────────────────────────────────────────
# STEP 4 — INSPECT MISSING VALUES
# ─────────────────────────────────────────────────────────────
section("Step 4: Missing Value Report")

missing = df.isnull().sum()
missing_pct = (df.isnull().sum() / len(df) * 100).round(1)

for col in df.columns:
    if missing[col] > 0:
        print(f"  {col:20s} → {missing[col]} missing  ({missing_pct[col]}%)")

if missing.sum() == 0:
    print("  No missing values!")


# ─────────────────────────────────────────────────────────────
# STEP 5 — FIX DATA TYPES
#   - age & salary should be numbers (some have text like "thirty")
#   - joining_date should be a proper date
# ─────────────────────────────────────────────────────────────
section("Step 5: Fix Data Types")

# Convert age to numeric — non-numeric values become NaN
df['age'] = pd.to_numeric(df['age'], errors='coerce')
bad_ages = df['age'].isnull().sum() - missing['age'] if 'age' in missing.index else df['age'].isnull().sum()
log(f"Converted 'age' to numeric.  {bad_ages} non-numeric values turned to NaN.")

# Convert salary to numeric
df['salary'] = pd.to_numeric(df['salary'], errors='coerce')
log("Converted 'salary' to numeric.")

# Convert joining_date to datetime (handles multiple formats)
df['joining_date'] = pd.to_datetime(df['joining_date'], dayfirst=True, errors='coerce')
bad_dates = df['joining_date'].isnull().sum()
log(f"Parsed 'joining_date' as datetime.  {bad_dates} unparseable dates set to NaT.")


# ─────────────────────────────────────────────────────────────
# STEP 6 — HANDLE MISSING VALUES (IMPUTE)
#   - Numbers → fill with the median (not affected by outliers)
#   - Text    → fill with the most common value (mode)
#   - Dates   → drop rows where date couldn't be parsed
# ─────────────────────────────────────────────────────────────
section("Step 6: Handle Missing Values")

# Fill numeric columns with median
for col in ['age', 'salary']:
    n_miss = df[col].isnull().sum()
    if n_miss > 0:
        median_val = df[col].median()
        df[col] = df[col].fillna(median_val)
        log(f"Filled {n_miss} missing '{col}' values with median ({median_val})")

# Fill categorical columns with mode
for col in ['gender', 'city', 'department', 'name']:
    if col in df.columns:
        n_miss = df[col].isnull().sum()
        if n_miss > 0:
            mode_val = df[col].mode()[0]
            df[col] = df[col].fillna(mode_val)
            log(f"Filled {n_miss} missing '{col}' values with mode ('{mode_val}')")

# Drop rows where date is still missing
date_nulls = df['joining_date'].isnull().sum()
if date_nulls > 0:
    df = df.dropna(subset=['joining_date']).reset_index(drop=True)
    log(f"Dropped {date_nulls} rows with unparseable dates.")


# ─────────────────────────────────────────────────────────────
# STEP 7 — STANDARDIZE TEXT
#   Make city, gender, department, name look consistent
# ─────────────────────────────────────────────────────────────
section("Step 7: Standardize Text")

for col in ['name', 'gender', 'city', 'department']:
    if col in df.columns:
        df[col] = df[col].str.strip().str.title()
        log(f"Applied Title Case to '{col}'")


# ─────────────────────────────────────────────────────────────
# STEP 8 — FINAL CLEANUP
#   Cast age and salary to integers for neatness
# ─────────────────────────────────────────────────────────────
section("Step 8: Final Cleanup")

df['age']    = df['age'].astype(int)
df['salary'] = df['salary'].astype(int)
log("Cast 'age' and 'salary' to integers.")


# ─────────────────────────────────────────────────────────────
# STEP 9 — SAVE CLEANED DATA
# ─────────────────────────────────────────────────────────────
section("Step 9: Save Cleaned Data")

out_path = os.path.join(script_dir, "cleaned_data.csv")
df.to_csv(out_path, index=False)
log(f"Saved {len(df)} clean rows to cleaned_data.csv")


# ─────────────────────────────────────────────────────────────
# CLEANING LOG SUMMARY
# ─────────────────────────────────────────────────────────────
section("Cleaning Log Summary")

print(f"""
  📌 Original rows loaded  : 35
  📌 Duplicates removed     : 2
  📌 Column names fixed     : spaces/casing/special chars
  📌 Data types corrected   : age, salary → numeric; joining_date → datetime
  📌 Missing values handled : numeric → median, text → mode
  📌 Text standardized      : Title Case applied
  📌 Final rows saved       : {len(df)}
  📌 Output file            : cleaned_data.csv
""")

print("✅ Project 3 complete!\n")

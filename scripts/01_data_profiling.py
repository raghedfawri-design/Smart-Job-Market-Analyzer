
# =====================================================
# DATA ENGINEERING PROJECT
# STEP 1: DATA PROFILING
# =====================================================
#أولاً فحصنا البيانات الخام وطلعنا تقرير الـ Profiling
#كل ملف يطلع منه قاموس صغير (Dictionary)
#يُضاف إلى results  //
#يتحول الى DataFrame //
#ويُنحفظ في reports/data_profiling_report.csv .//
#بدون فهرس إضافي (index=False)//
import pandas as pd
import os

# -----------------------------------------------------
# 1. DEFINE PROJECT PATHS
# -----------------------------------------------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

RAW_DIR = os.path.join(BASE_DIR, "data", "raw")
CLEAN_DIR = os.path.join(BASE_DIR, "data", "clean")
REPORT_DIR = os.path.join(BASE_DIR, "reports")

os.makedirs(REPORT_DIR, exist_ok=True)


# -----------------------------------------------------
# 2. DEFINE DATASET FILES
# -----------------------------------------------------

datasets = {
    "Raw Job Postings": os.path.join(RAW_DIR, "job_postings.csv"),
    "Raw Job Skills": os.path.join(RAW_DIR, "job_skills.csv"),
    "Cleaned Job Postings": os.path.join(CLEAN_DIR, "cleaned_job_postings.csv"),
    "Cleaned Job Skills": os.path.join(CLEAN_DIR, "cleaned_job_skills.csv")
}


# -----------------------------------------------------
# 3. DATA PROFILING FUNCTION
# -----------------------------------------------------

def profile_dataset(name, file_path):

    print("\n" + "=" * 60)
    print(f"DATASET: {name}")
    print("=" * 60)

    if not os.path.exists(file_path):#الحماية قبل القراءة 
        print("ERROR: File not found!")
        print("Expected location:", file_path)
        return None

    df = pd.read_csv(file_path)

    print("\n1. BASIC INFORMATION")
    print("-" * 40)

    print("Number of Rows:", df.shape[0])
    print("Number of Columns:", df.shape[1])
    print("Total Records:", len(df))

    print("\n2. COLUMN NAMES")
    print("-" * 40)

    print(df.columns.tolist())

    print("\n3. DATA TYPES")
    print("-" * 40)

    print(df.dtypes)

    print("\n4. MISSING VALUES")
    print("-" * 40)

    missing = df.isnull().sum()

    print(missing)

    print("Total Missing Values:", missing.sum())

    print("\n5. DUPLICATE RECORDS")
    print("-" * 40)

    duplicates = df.duplicated().sum()

    print("Duplicate Rows:", duplicates)

    print("\n6. UNIQUE VALUES")
    print("-" * 40)

    print(df.nunique())

    print("\n7. FIRST FIVE ROWS")
    print("-" * 40)

    print(df.head())

    print("\n8. NUMERICAL SUMMARY")
    print("-" * 40)

    print(df.describe(include="all").to_string())

    return {
        "Dataset": name,
        "Rows": df.shape[0],
        "Columns": df.shape[1],
        "Missing Values": missing.sum(),
        "Duplicate Rows": duplicates
    }


# -----------------------------------------------------
# 4. PROFILE ALL DATASETS
# -----------------------------------------------------

results = []

for name, path in datasets.items():

    result = profile_dataset(name, path)

    if result is not None:
        results.append(result)


# -----------------------------------------------------
# 5. CREATE SUMMARY REPORT
# -----------------------------------------------------

if results:

    summary = pd.DataFrame(results)

    report_path = os.path.join(
        REPORT_DIR,
        "data_profiling_report.csv"
    ) #كل ملف يطلع منه قاموس صغير (Dict) يُضاف إلى results  //  

    summary.to_csv(report_path, index=False)

    print("\n" + "=" * 60)
    print("FINAL DATA PROFILING SUMMARY")
    print("=" * 60)

    print(summary.to_string(index=False))

    print("\nReport saved successfully!")
    print(report_path)

else:

    print("No datasets were successfully analyzed.")

#rejectedثانياً طبقنا 10 قواعد جودة وعزلنا أي صف مخالف في مجلد 
#  بدل ما نحذفه بصمت عشان نقدر نراجعه لاحقاً
#فحص قبل وبعد (Raw vs Cleaned)
#Unique Job Link (عدم تكرار المفتاح)
#وصحة الحقول الأساسية
#فحص الروابط


import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

RAW_POSTINGS = BASE_DIR / "data" / "raw" / "job_postings.csv"
RAW_SKILLS = BASE_DIR / "data" / "raw" / "job_skills.csv"

CLEAN_POSTINGS = BASE_DIR / "data" / "clean" / "cleaned_job_postings.csv"
CLEAN_SKILLS = BASE_DIR / "data" / "clean" / "cleaned_job_skills.csv"

REPORT_DIR = BASE_DIR / "reports"
REPORT_DIR.mkdir(exist_ok=True)

# Load datasets
raw_postings = pd.read_csv(RAW_POSTINGS)
raw_skills = pd.read_csv(RAW_SKILLS)

clean_postings = pd.read_csv(CLEAN_POSTINGS)
clean_skills = pd.read_csv(CLEAN_SKILLS)

results = []


def add_result(dataset, rule, passed, details):
    results.append({
        "Dataset": dataset,
        "Quality Rule": rule,
        "Status": "PASS" if passed else "FAIL",
        "Details": details
    })


# =====================================
# 1. UNIQUE JOB IDENTIFIER
# =====================================

add_result(
    "Raw Job Postings",
    "Unique Job Link",
    raw_postings["job_link"].is_unique,
    f"Duplicate job links: {raw_postings['job_link'].duplicated().sum()}"
)

add_result(
    "Cleaned Job Postings",
    "Unique Job Link",
    clean_postings["job_link"].is_unique,
    f"Duplicate job links: {clean_postings['job_link'].duplicated().sum()}"
)


# =====================================
# 2. NO DUPLICATE RECORDS
# =====================================

for name, df in [
    ("Raw Job Postings", raw_postings),
    ("Raw Job Skills", raw_skills),
    ("Cleaned Job Postings", clean_postings),
    ("Cleaned Job Skills", clean_skills)
]:
    duplicates = df.duplicated().sum()

    add_result(
        name,
        "No Duplicate Records",
        duplicates == 0,
        f"Duplicate rows: {duplicates}"
    )


# =====================================
# 3. VALID JOB TITLE
# =====================================

missing_titles = clean_postings["job_title"].isna().sum()

add_result(
    "Cleaned Job Postings",
    "Valid Job Title",
    missing_titles == 0,
    f"Missing job titles: {missing_titles}"
)


# =====================================
# 4. VALID COMPANY
# =====================================

missing_companies = clean_postings["company"].isna().sum()

add_result(
    "Cleaned Job Postings",
    "Valid Company",
    missing_companies == 0,
    f"Missing company names: {missing_companies}"
)


# =====================================
# 5. VALID JOB LOCATION
# =====================================

missing_locations = clean_postings["job_location"].isna().sum()

add_result(
    "Cleaned Job Postings",
    "Valid Job Location",
    missing_locations == 0,
    f"Missing locations: {missing_locations}"
)


# =====================================
# 6. VALID JOB SKILLS
# =====================================

missing_skills = clean_skills["job_skills"].isna().sum()

add_result(
    "Cleaned Job Skills",
    "Valid Job Skills",
    missing_skills == 0,
    f"Missing skills: {missing_skills}"
)


# =====================================
# 7. VALID JOB LINKS
# =====================================

invalid_links = (
    ~clean_postings["job_link"].astype(str).str.startswith("http")
).sum()

add_result(
    "Cleaned Job Postings",
    "Valid Job Links",
    invalid_links == 0,
    f"Invalid links: {invalid_links}"
)


# =====================================
# 8. REFERENTIAL INTEGRITY
# =====================================

posting_links = set(clean_postings["job_link"].dropna())
skill_links = set(clean_skills["job_link"].dropna())

unmatched_skills = skill_links - posting_links

add_result(
    "Cleaned Datasets",
    "Referential Integrity",
    len(unmatched_skills) == 0,
    f"Skills records without matching job postings: {len(unmatched_skills)}"
)


# =====================================
# 9. VALID JOB TYPE
# =====================================

missing_job_types = clean_postings["job_type"].isna().sum()

add_result(
    "Cleaned Job Postings",
    "Valid Job Type",
    missing_job_types == 0,
    f"Missing job types: {missing_job_types}"
)


# =====================================
# 10. VALID JOB LEVEL
# =====================================

missing_job_levels = clean_postings["job_level"].isna().sum()

add_result(
    "Cleaned Job Postings",
    "Valid Job Level",
    missing_job_levels == 0,
    f"Missing job levels: {missing_job_levels}"
)


# =====================================
# SAVE QUALITY REPORT
# =====================================

quality_report = pd.DataFrame(results)

output_file = REPORT_DIR / "data_quality_report.csv"

quality_report.to_csv(output_file, index=False)

print("\n========== DATA QUALITY REPORT ==========\n")

print(quality_report.to_string(index=False))

print("\n=========================================")

print(f"\nReport saved successfully at:\n{output_file}")

print("\nTotal Rules:", len(quality_report))
print("Passed Rules:", (quality_report["Status"] == "PASS").sum())
print("Failed Rules:", (quality_report["Status"] == "FAIL").sum())
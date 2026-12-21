from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
CLEAN_DIR = BASE_DIR / "data" / "clean"
REJECTED_DIR = BASE_DIR / "data" / "rejected"
REPORT_DIR = BASE_DIR / "reports"

CLEAN_DIR.mkdir(parents=True, exist_ok=True)
REJECTED_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)

postings = pd.read_csv(RAW_DIR / "job_postings.csv", low_memory=False)
skills = pd.read_csv(RAW_DIR / "job_skills.csv", low_memory=False)

text_cols_postings = ["job_link", "job_title", "company", "job_location", "job_type", "job_level"]
for col in text_cols_postings:
    if col in postings.columns:
        postings[col] = postings[col].astype(str).str.strip()
        postings.loc[postings[col].isin(["", "nan", "None", "null"]), col] = pd.NA

reasons_p = pd.Series("", index=postings.index)

def add_reason(series, mask, reason):
    updated = series.copy()
    updated[mask & (updated == "")] = reason
    updated[mask & (updated != "") & (~updated.str.contains(reason, regex=False))] += f" | {reason}"
    return updated

reasons_p = add_reason(reasons_p, postings["job_link"].isna(), "missing_job_link")
reasons_p = add_reason(reasons_p, ~postings["job_link"].fillna("").str.startswith("http"), "invalid_job_link")
reasons_p = add_reason(reasons_p, postings["job_link"].notna() & postings.duplicated(subset=["job_link"], keep="first"), "duplicate_job_link")
reasons_p = add_reason(reasons_p, postings["job_title"].isna(), "missing_job_title")
reasons_p = add_reason(reasons_p, postings["company"].isna(), "missing_company")
reasons_p = add_reason(reasons_p, postings["job_location"].isna(), "missing_job_location")

postings_rejected = postings[reasons_p != ""].copy()
postings_rejected["reject_reason"] = reasons_p[reasons_p != ""]

postings_clean = postings[reasons_p == ""].copy()

if "job_type" in postings_clean.columns:
    postings_clean["job_type"] = postings_clean["job_type"].fillna("Unknown")
if "job_level" in postings_clean.columns:
    postings_clean["job_level"] = postings_clean["job_level"].fillna("Not Specified")

postings_clean["title_word_count"] = postings_clean["job_title"].str.split().str.len()
postings_clean["is_remote"] = postings_clean["job_location"].str.contains("remote", case=False, na=False)

for col in ["job_link", "job_skills"]:
    if col in skills.columns:
        skills[col] = skills[col].astype(str).str.strip()
        skills.loc[skills[col].isin(["", "nan", "None", "null"]), col] = pd.NA

reasons_s = pd.Series("", index=skills.index)
reasons_s = add_reason(reasons_s, skills["job_link"].isna(), "missing_job_link")
reasons_s = add_reason(reasons_s, skills["job_skills"].isna(), "missing_job_skills")
reasons_s = add_reason(reasons_s, skills.duplicated(keep="first"), "duplicate_row")

valid_links = set(postings_clean["job_link"].dropna())
reasons_s = add_reason(reasons_s, skills["job_link"].notna() & (~skills["job_link"].isin(valid_links)), "unmatched_job_link")

skills_rejected = skills[reasons_s != ""].copy()
skills_rejected["reject_reason"] = reasons_s[reasons_s != ""]

skills_clean = skills[reasons_s == ""].copy()
skills_clean["skills_count"] = skills_clean["job_skills"].str.split(",").str.len()

postings_clean.to_parquet(CLEAN_DIR / "cleaned_job_postings.parquet", index=False)
skills_clean.to_parquet(CLEAN_DIR / "cleaned_job_skills.parquet", index=False)

postings_clean.to_csv(CLEAN_DIR / "cleaned_job_postings.csv", index=False)
skills_clean.to_csv(CLEAN_DIR / "cleaned_job_skills.csv", index=False)

postings_rejected.to_csv(REJECTED_DIR / "rejected_job_postings.csv", index=False)
skills_rejected.to_csv(REJECTED_DIR / "rejected_job_skills.csv", index=False)

print("=== CLEAN STEP COMPLETED ===")
print(f"Postings clean: {len(postings_clean):,} | rejected: {len(postings_rejected):,}")
print(f"Skills   clean: {len(skills_clean):,} | rejected: {len(skills_rejected):,}")

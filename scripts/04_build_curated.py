# data/clean/يقرأ الوظائف والمهارات المنظفة من 
# (job_key, company_id, location_id, job_meta_id).ويولّد مفاتيح ربط رقمية 
# Star Schema من 5 ملفات Parquet في data/curated/يبني 
# bridge_job_skills.ويربط المهارات بالوظائف عبر 
# documentation/data_catalog.csv يصدّر كتالوج الجداول في  لسهولة التوثيق
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
CLEAN_DIR = BASE_DIR / "data" / "clean"
CURATED_DIR = BASE_DIR / "data" / "curated"
DOC_DIR = BASE_DIR / "documentation"

CURATED_DIR.mkdir(parents=True, exist_ok=True)
DOC_DIR.mkdir(parents=True, exist_ok=True)

postings = pd.read_parquet(CLEAN_DIR / "cleaned_job_postings.parquet").copy()
skills = pd.read_parquet(CLEAN_DIR / "cleaned_job_skills.parquet").copy()

postings["job_key"] = postings.index + 1

dim_company = (
    postings[["company"]]
    .drop_duplicates()
    .reset_index(drop=True)
)
dim_company["company_id"] = dim_company.index + 1
dim_company = dim_company[["company_id", "company"]]

dim_location = (
    postings[["job_location", "is_remote"]]
    .drop_duplicates()
    .reset_index(drop=True)
)
dim_location["location_id"] = dim_location.index + 1
dim_location = dim_location[["location_id", "job_location", "is_remote"]]

dim_job_meta = (
    postings[["job_type", "job_level"]]
    .drop_duplicates()
    .reset_index(drop=True)
)
dim_job_meta["job_meta_id"] = dim_job_meta.index + 1
dim_job_meta = dim_job_meta[["job_meta_id", "job_type", "job_level"]]

fact_job_postings = (
    postings
    .merge(dim_company, on="company", how="left")
    .merge(dim_location, on=["job_location", "is_remote"], how="left")
    .merge(dim_job_meta, on=["job_type", "job_level"], how="left")
)

fact_cols = [
    "job_key",
    "job_link",
    "job_title",
    "company_id",
    "location_id",
    "job_meta_id",
    "title_word_count",
]
fact_cols = [c for c in fact_cols if c in fact_job_postings.columns]
fact_job_postings = fact_job_postings[fact_cols].drop_duplicates(subset=["job_link"])

bridge_job_skills = (
    skills
    .merge(fact_job_postings[["job_key", "job_link"]], on="job_link", how="inner")
)
bridge_cols = [c for c in ["job_key", "job_link", "job_skills", "skills_count"] if c in bridge_job_skills.columns]
bridge_job_skills = bridge_job_skills[bridge_cols]

fact_job_postings.to_parquet(CURATED_DIR / "fact_job_postings.parquet", index=False)
dim_company.to_parquet(CURATED_DIR / "dim_company.parquet", index=False)
dim_location.to_parquet(CURATED_DIR / "dim_location.parquet", index=False)
dim_job_meta.to_parquet(CURATED_DIR / "dim_job_meta.parquet", index=False)
bridge_job_skills.to_parquet(CURATED_DIR / "bridge_job_skills.parquet", index=False)

catalog = pd.DataFrame([
    {"table_name": "fact_job_postings", "role": "Fact", "primary_key": "job_key", "grain": "One row per job posting"},
    {"table_name": "dim_company", "role": "Dimension", "primary_key": "company_id", "grain": "One row per company"},
    {"table_name": "dim_location", "role": "Dimension", "primary_key": "location_id", "grain": "One row per location/remote flag"},
    {"table_name": "dim_job_meta", "role": "Dimension", "primary_key": "job_meta_id", "grain": "One row per job_type & job_level"},
    {"table_name": "bridge_job_skills", "role": "Bridge/Fact", "primary_key": "job_key + job_skills", "grain": "Job skills mapping"},
])
catalog.to_csv(DOC_DIR / "data_catalog.csv", index=False)

print("=== CURATED STEP COMPLETED ===")
print("Tables created in data/curated/: 5 Parquet tables")
print("Catalog saved at:", DOC_DIR / "data_catalog.csv")

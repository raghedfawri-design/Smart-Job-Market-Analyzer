# Smart Global Job Market Analyzer

A local end-to-end **Data Engineering** pipeline built with **Python (pandas, pyarrow)**, **Parquet**, **SQL**, **KNIME Analytics Platform**, and **Power BI** (developed as a cost-free local alternative to AWS Glue).

## Project Structure
```text
Data_Engineering_Project/
├── data/
│   ├── raw/            # Raw LinkedIn Job Postings (2023-2024) + region_benchmarks.json
│   ├── clean/          # Cleaned datasets saved as CSV and Parquet
│   ├── curated/        # Star Schema tables (Parquet)
│   └── rejected/       # Rows isolated by Data Quality rules
├── scripts/            # Python ETL & benchmark scripts
├── sql/                # Analytical SQL queries (01_smart_job_market_queries.sql)
├── reports/            # Profiling, quality, benchmark & KNIME summary reports
├── dashboard/          # Power BI dashboard (smart_job_market_dashboard.pbix)
└── documentation/      # Workflow screenshots & project docs
Pipeline Execution Order
01_data_profiling.py — Inspects raw schema, data types, and missing values.
02_data_quality.py — Applies data quality rules and isolates rejected rows in data/rejected/.
03_clean_and_parquet.py — Cleans data and exports CSV & Parquet files to data/clean/.
04_build_curated.py — Builds the Star Schema tables in data/curated/.
05_benchmark_csv_vs_parquet.py — Benchmarks storage size and read time between CSV and Parquet.
Star Schema (data/curated/)
fact_job_postings
dim_company
dim_location
dim_job_meta
bridge_job_skills
CSV vs. Parquet Benchmark
Format,Size (MB),Read Time (Sec)
CSV,3.59,0.0576
Parquet,0.88,0.2450
Parquet reduced storage size by ~75.5% compared to CSV.

Analytics & Visualization
KNIME Workflow: Reads raw job postings & skills, joins on job_link, aggregates unique job counts per company, and exports reports/knime_summary.csv.
SQL Queries: 7 analytical queries stored in sql/01_smart_job_market_queries.sql.
Power BI Dashboard: dashboard/smart_job_market_dashboard.pbix visualizing total postings, top hiring companies, remote work distribution, and job types/levels.

#قياس الحجم (stat().st_size)
#قياس زمن القراءة

import time
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
CLEAN_DIR = BASE_DIR / "data" / "clean"
REPORT_DIR = BASE_DIR / "reports"
REPORT_DIR.mkdir(parents=True, exist_ok=True)

csv_path = CLEAN_DIR / "cleaned_job_postings.csv"
parquet_path = CLEAN_DIR / "cleaned_job_postings.parquet"

csv_size_mb = csv_path.stat().st_size / (1024 * 1024)
parquet_size_mb = parquet_path.stat().st_size / (1024 * 1024)

t0 = time.perf_counter()
_ = pd.read_csv(csv_path, low_memory=False)
csv_read_sec = time.perf_counter() - t0

t0 = time.perf_counter()
_ = pd.read_parquet(parquet_path)
parquet_read_sec = time.perf_counter() - t0

bench = pd.DataFrame([
    {"Format": "CSV", "Size_MB": round(csv_size_mb, 2), "Read_Time_Sec": round(csv_read_sec, 4)},
    {"Format": "Parquet", "Size_MB": round(parquet_size_mb, 2), "Read_Time_Sec": round(parquet_read_sec, 4)},
])
out_path = REPORT_DIR / "benchmark_csv_vs_parquet.csv"
bench.to_csv(out_path, index=False)
print(bench.to_string(index=False))

import pandas as pd

jobs = pd.read_csv("data/raw/jobs.csv")

summary = (
    jobs.groupby("company")
    .size()
    .reset_index(name="job_count")
    .sort_values("job_count" , ascending=False)
)

summary.to_csv(
    "data/processed/company_summary.csv",
    index=False
)

print(summary)

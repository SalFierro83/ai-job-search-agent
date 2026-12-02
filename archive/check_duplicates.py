import pandas as pd

jobs = pd.read_csv("data/raw/jobs.csv")

print(
    jobs.groupby(
        ["company", "job_title"]
    ).size()
)
import pandas as pd

jobs = pd.read_csv("data/raw/jobs.csv")

jobs_by_location = (
    jobs
    .groupby("location")
    .size()
    .sort_values(ascending=False)
)

print(jobs_by_location)

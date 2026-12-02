import pandas as pd

jobs = pd.read_csv("data/raw/jobs.csv")

Copenhagen_jobs = jobs[jobs["location"] == "Copenhagen"]

print(Copenhagen_jobs[["company","job_title","location"]])

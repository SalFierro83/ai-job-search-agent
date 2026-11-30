import pandas as pd

#Read data
jobs = pd.read_csv("data/raw/jobs.csv")

print("\nTOP LOCATIONS")
print("-" * 20)

print(jobs["location"].value_counts())

print("\nTOP JOB TITLES")
print("-" * 20)

print(jobs["job_title"].value_counts())
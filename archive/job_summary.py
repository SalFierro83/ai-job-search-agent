import pandas as pd

# Read dataset
jobs = pd.read_csv("data/raw/jobs.csv")

# Basic metrics
total_jobs = len(jobs)
unique_companies = jobs["company"].nunique()
unique_locations = jobs["location"].nunique()

print("JOB MARKET SUMMARY")
print("-" * 30)

print(f"Total jobs: {total_jobs}")
print(f"Unique companies: {unique_companies}")
print(f"Unique locations: {unique_locations}")

print("\nJobs by company:")
print(jobs["company"].value_counts())
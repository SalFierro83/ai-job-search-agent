import pandas as pd

matches = pd.read_csv(
    "data/processed/job_matches_v2.csv"
)

top_job = matches.iloc[0]

print("TOP RECOMMENDATION")
print("-" * 30)

print(f"Company: {top_job['company']}")
print(f"Role: {top_job['job_title']}")
print(f"Matched Skills: {top_job['matched_skills']}")
print(f"Match Score: {top_job['match_score']}")

if top_job["match_score"] >= 3:
    print("Recommendation: Strong Fit - Apply")
elif top_job["match_score"] >= 2:
    print("Recommendation: Moderate Fit")
else:
    print("Recommendation: Weak Fit")
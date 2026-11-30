import pandas as pd

matches = pd.read_csv(
    "data/processed/job_matches_v2.csv"
)

similarity = pd.read_csv(
    "data/processed/job_similarity.csv"
)

final = matches.merge(
    similarity,
    on=["company", "job_title"]
)

final["recommendation"] = final[
    "match_score"
].apply(
    lambda x:
    "Strong Fit" if x >= 3
    else "Moderate Fit" if x >= 2
    else "Weak Fit"
)

final.to_csv(
    "data/processed/final_job_dataset.csv",
    index=False
)

print(final)
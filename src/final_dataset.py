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

def recommend(row):

    if row["similarity_score"] >= 18:
        return "Strong Fit"

    elif row["similarity_score"] > 10:
        return "Moderate Fit"

    else:
        return "Weak Fit"


final["recommendation"] = final.apply(
    recommend,
    axis=1
)

final = final.sort_values(
    by="similarity_score",
    ascending=False
)

final.to_csv(
    "data/processed/final_job_dataset.csv",
    index=False
)

print(final)
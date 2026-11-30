import pandas as pd

jobs = pd.read_csv("data/raw/jobs.csv")

skills_df = pd.read_csv(
    "data/processed/candidate_skills.csv"
)

candidate_skills = (
    skills_df["skill"]
    .str.lower()
    .tolist()
)

results = []

for _, job in jobs.iterrows():

    description = str(job["description"]).lower()

    matched_skills = []

    for skill in candidate_skills:
        if skill in description:
            matched_skills.append(skill)

    score = len(matched_skills)

    results.append(
        {
            "company": job["company"],
            "job_title": job["job_title"],
            "match_score": score,
            "matched_skills": ", ".join(matched_skills)
        }
    )

results_df = pd.DataFrame(results)

results_df = results_df.sort_values(
    "match_score",
    ascending=False
)

print(results_df)

results_df.to_csv(
    "data/processed/job_matches_v2.csv",
    index=False
)
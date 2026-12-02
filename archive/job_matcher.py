import pandas as pd

# Read jobs
jobs = pd.read_csv("data/raw/jobs.csv")

# Read candidate skills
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

    matches = 0

    for skill in candidate_skills:
        if skill in description:
            matches += 1

    if len(candidate_skills) > 0:
        score = round(
            (matches / len(candidate_skills)) * 100,
            1
        )
    else:
        score = 0

    results.append(
        {
            "company": job["company"],
            "job_title": job["job_title"],
            "match_score": score
        }
    )

results_df = pd.DataFrame(results)

results_df = results_df.sort_values(
    "match_score",
    ascending=False
)

print(results_df)

results_df.to_csv(
    "data/processed/job_matches.csv",
    index=False
)
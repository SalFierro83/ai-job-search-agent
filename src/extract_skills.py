import pandas as pd

with open("data/my_cv.txt", "r", encoding="utf-8") as file:
    cv_text = file.read().lower()

skills = [
    "python",
    "sql",
    "tableau",
    "excel",
    "analytics",
    "reporting",
    "dashboard",
    "data visualisation",
    "power bi",
    "pandas"
]

found_skills = []

for skill in skills:
    if skill in cv_text:
        found_skills.append(skill)

skills_df = pd.DataFrame(
    {"skill": found_skills}
)

print(skills_df)

skills_df.to_csv(
    "data/processed/candidate_skills.csv",
    index=False
)
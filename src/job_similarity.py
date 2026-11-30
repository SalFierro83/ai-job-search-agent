import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Read CV
with open("data/my_cv.txt", "r", encoding="utf-8") as file:
    cv_text = file.read()

# Read jobs
jobs = pd.read_csv("data/raw/jobs.csv")

results = []

for _, job in jobs.iterrows():

    job_description = str(job["description"])

    documents = [
        cv_text,
        job_description
    ]

    vectorizer = TfidfVectorizer()

    matrix = vectorizer.fit_transform(documents)

    similarity = cosine_similarity(
        matrix[0:1],
        matrix[1:2]
    )[0][0]

    results.append(
        {
            "company": job["company"],
            "job_title": job["job_title"],
            "similarity_score": round(similarity * 100, 1)
        }
    )

results_df = pd.DataFrame(results)

results_df = results_df.sort_values(
    "similarity_score",
    ascending=False
)

print(results_df)

results_df.to_csv(
    "data/processed/job_similarity.csv",
    index=False
)
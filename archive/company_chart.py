import pandas as pd
import matplotlib.pyplot as plt

jobs = pd.read_csv("data/raw/jobs.csv")

jobs_by_company = jobs["company"].value_counts()

jobs_by_company.plot(
    kind="bar",
    figsize=(10, 5)
)

plt.title("Jobs by Company")
plt.xlabel("Company")
plt.ylabel("Number of Jobs")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("outputs/jobs_by_company.png")

print("Company chart saved!")
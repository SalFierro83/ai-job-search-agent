import pandas as pd
import matplotlib.pyplot as plt

# Read data
jobs = pd.read_csv("data/raw/jobs.csv")

# Count jobs by location
jobs_by_location = jobs["location"].value_counts()

# Create chart
jobs_by_location.plot(kind="bar")

plt.title("Jobs by Location")
plt.xlabel("Location")
plt.ylabel("Number of Jobs")

plt.tight_layout()

plt.savefig("outputs/jobs_by_location.png")

print("Chart saved successfully!")
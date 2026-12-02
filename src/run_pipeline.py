import os

print("Running skill extraction...")
os.system("python src/extract_skills.py")

print("\nRunning ATS matching...")
os.system("python src/job_matcher_v2.py")

print("\nRunning NLP similarity scoring...")
os.system("python src/job_similarity.py")

print("\nBuilding final dataset...")
os.system("python src/final_dataset.py")

print("\nPipeline completed successfully!")
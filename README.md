AI Job Search Agent

An AI-powered analytics project that evaluates job opportunities by comparing a candidate's CV against job descriptions using ATS-style matching and Natural Language Processing (NLP).

-Overview-
Finding relevant jobs can be a time-consuming process. This project automates part of that workflow by:

-Extracting skills from a CV
-Matching skills against job descriptions
-Scoring opportunities using ATS-style keyword matching
-Measuring CV-job similarity using NLP
-Generating job recommendations
-Producing data ready for Power BI dashboards

The goal is to help identify which roles are the strongest match based on a candidate's experience and skills.

-Features-

 Skill Extraction -> Extracts technical skills from a CV, including:

SQL
Python
Excel
Tableau
Analytics
Reporting
Dashboard Development
Data Visualisation
Pandas

ATS Keyword Matching -> Compares extracted skills against job descriptions to identify:

Matching skills
Match score
Skill overlap

NLP Similarity Scoring -> Uses:

TF-IDF Vectorisation
Cosine Similarity
to compare complete CV content against job descriptions.

Recommendation Engine -> Categorises opportunities as:

  Score	      Recommendation
High Match	     Strong Fit
Medium Match	 Moderate Fit
Low Match	     Weak Fit

-Project Architecture-

          CV
           │
           ▼
   Skill Extraction
           │
           ▼
   Candidate Skills
           │
           ▼
     ATS Matching
           │
           ▼
     Match Scores

Jobs Dataset ──────► NLP Similarity
                         │
                         ▼
                 Similarity Scores
                         │
                         ▼
                 Recommendation Engine
                         │
                         ▼
                 Power BI Dashboard

-Technologies Used-

  Category	             Technology
Programming	               Python
Data Analysis	           Pandas
Visualisation	           Matplotlib
     NLP	                       Scikit-learn
Similarity Analysis	       TF-IDF, Cosine Similarity
Version Control	           Git
Repository Hosting	       GitHub
Business Intelligence	   Power BI

_Project Structure_

ai-job-search-agent/

├── data/
│   ├── raw/
│   │   └── jobs.csv
│   │
│   └── processed/
│       ├── candidate_skills.csv
│       ├── company_summary.csv
│       ├── job_matches.csv
│       ├── job_matches_v2.csv
│       ├── job_similarity.csv
│       └── final_job_dataset.csv
│
├── outputs/
│   ├── jobs_by_company.png
│   └── jobs_by_location.png
│
├── src/
│   ├── extract_skills.py
│   ├── job_matcher.py
│   ├── job_matcher_v2.py
│   ├── job_similarity.py
│   ├── final_dataset.py
│   └── other analytical scripts
│
├── requirements.txt
└── README.md

-Example Results-

Company	         Match Score	Similarity Score	Recommendation
Novo Nordisk	       3	         20.0	          Strong Fit
Lenus	               3	         19.6	          Strong Fit
Pleo	               3	         18.3	          Strong Fit
Lunar	               3	         14.0	          Strong Fit
Too Good To Go	       2	         14.5	          Moderate Fit

-Visualisations-
Jobs by Location
![Jobs by Location]
(outputs/jobs_by_location.png)

Jobs by Company
![Jobs by Company]
(outputs/jobs_by_company.png)

-Business Value-

This project demonstrates an end-to-end analytics workflow:

-Data collection
-Data cleaning
-Feature extraction
-NLP analysis
-Recommendation systems
-Data visualisation
-Dashboard preparation

It replicates many of the processes used in modern recruitment analytics and recommendation systems.

-Future Improvements-

-Automated scraping from company career pages
-LinkedIn integration
-Application tracking workflow
-Email recommendation system
-LLM-powered job analysis
-Embedding-based similarity matching
-Automated dashboard refreshes

Author
Salvatore (Sal) Fierro

Aspiring Data Analyst | Business Analytics & Data Science Student

Key Skills Demonstrated
Python • Pandas • Data Cleaning • ETL • NLP • TF-IDF • Cosine Similarity • Git • GitHub • Power BI • Data Visualisation
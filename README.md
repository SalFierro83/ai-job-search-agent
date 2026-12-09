# AI Job Search Agent

## Overview

This project evaluates job opportunities by comparing a candidate's CV against job descriptions. It combines keyword-based ATS matching and Natural Language Processing (NLP) to identify suitable roles and generate recommendations.

---

## Dashboard Preview

![AI Job Search Agent Dashboard](outputs/dashboard_overview.png)

---

## Objective

The aim of the project is to automate part of the job search process by analysing how well a candidate's skills and experience align with available opportunities.

---

## Technologies Used

The project was built using:

- Python
- Pandas
- Scikit-learn
- Matplotlib
- Git & GitHub
- Power BI

---

## Project Workflow

The project follows the following process:

```text
CV
↓
Skill Extraction
↓
ATS Matching
↓
NLP Similarity Scoring
↓
Job Recommendations
↓
Power BI Dashboard
```

---

## Skill Extraction

Skills are extracted from the candidate's CV and stored for further analysis.

Examples include:

- SQL
- Python
- Excel
- Tableau
- Analytics
- Reporting

---

## ATS Matching

The extracted skills are compared with job descriptions to identify matching keywords and calculate a match score.

The result is a ranked list of opportunities based on skill overlap.

---

## NLP Similarity Analysis

TF-IDF Vectorisation and Cosine Similarity are used to compare the full content of the CV with each job description.

This provides a similarity score that goes beyond simple keyword matching.

---

## Recommendation Engine

Each opportunity is categorised into one of three recommendation levels:

- Strong Fit
- Moderate Fit
- Weak Fit

This makes it easier to prioritise job applications.

---

## Example Results

| Company | Similarity Score | Recommendation |
|----------|----------------:|---------------|
| Novo Nordisk | 20.0 | Strong Fit |
| Lenus | 19.6 | Strong Fit |
| Pleo | 18.3 | Strong Fit |
| Lunar | 14.0 | Strong Fit |

---

## Visualisations

### Jobs by Company

![Jobs by Company](outputs/jobs_by_company.png)

### Jobs by Location

![Jobs by Location](outputs/jobs_by_location.png)

---

## Future Improvements

Potential future enhancements include:

- Automated job collection from company career pages
- LinkedIn integration
- Application tracking
- Email notifications
- Advanced NLP models

---

## Author

Sal Fierro

Business Analytics & Data Science Student
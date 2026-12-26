# SkillGap — Resume & Job Description Matcher

A lightweight web app that compares a PDF resume against a job description using **TF-IDF cosine similarity**, highlights matched and missing technical skills, and runs a **Claim Check** to flag skills not backed by project, experience, or certification sections.

## Features
- **PDF Parsing:** Extracts clean text from uploaded PDF resumes using `pdfplumber`.
- **Match Score:** Computes similarity between the resume and job description with `scikit-learn` (`TfidfVectorizer` + cosine similarity).
- **Skill Gap Breakdown:** Separates matched skills from missing skills against a configurable skill bank.
- **Claim Check:** Flags listed skills that do not appear in evidence sections (`Projects`, `Experience`, `Certifications`, or `Internship`).

## Tech Stack
- Python 3.11
- Streamlit
- pdfplumber
- scikit-learn

## Run Locally
```bash
pip install -r requirements.txt
python -m streamlit run app.py
```

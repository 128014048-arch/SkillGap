# SkillGap — Resume & JD Matcher

A Streamlit web app that compares a resume PDF against a job description using TF-IDF similarity, highlights matched and missing skills, and runs a basic claim check.

## Live Demo
https://skillgap-wmydnr8gkxfp2tsae6eziq.streamlit.app/

## Features
- **PDF Parsing:** Extracts text from uploaded resume PDFs using `pdfplumber`.
- **Match Score:** Computes TF-IDF cosine similarity between the resume and job description.
- **Skill Gap Analysis:** Lists matched skills and missing skills side by side.
- **Claim Check:** Flags resume skills not found near Projects, Experience, Certifications, or Internship sections.

## Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

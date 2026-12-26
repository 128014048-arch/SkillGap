import re
import pdfplumber
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

SKILL_BANK = [
    "python", "java", "c", "c++", "sql", "postgresql", "html", "css",
    "javascript", "react", "streamlit", "flask", "django", "scikit-learn",
    "pandas", "numpy", "git", "github", "docker", "linux", "aws", "rest api",
]


def extract_pdf_text(pdf_path):
    parts = []
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
            if text:
                parts.append(text)
    return " ".join(" ".join(parts).split())


def compute_similarity(resume_text, jd_text):
    vectorizer = TfidfVectorizer(stop_words="english")
    matrix = vectorizer.fit_transform([resume_text, jd_text])
    score = cosine_similarity(matrix[0:1], matrix[1:2])[0][0]
    return round(float(score) * 100, 1)


def extract_skills(text):
    lowered = text.lower()
    found = []
    for skill in SKILL_BANK:
        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"
        if re.search(pattern, lowered):
            found.append(skill)
    return found


def analyze_match(resume_text, jd_text):
    score = compute_similarity(resume_text, jd_text)
    resume_skills = set(extract_skills(resume_text))
    jd_skills = set(extract_skills(jd_text))

    matched = sorted(resume_skills & jd_skills)
    missing = sorted(jd_skills - resume_skills)
    # Claim Check: flags skills mentioned in the resume that do not appear in a Projects/Experience/Certifications context
    evidence_sections = " ".join(
        re.findall(
            r"(?:projects|experience|certifications|internship)[\s\S]{0,600}",
            resume_text.lower(),
        )
    )
    unverified_claims = sorted(
        s for s in resume_skills if s not in evidence_sections
    )

    return {
        "score": score,
        "matched": matched,
        "missing": missing,
        "unverified_claims": unverified_claims,
    }
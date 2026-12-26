import streamlit as st
from matcher import analyze_match, extract_pdf_text

st.set_page_config(page_title="SkillGap", page_icon="🎯", layout="wide")
st.title("SkillGap — Resume & JD Matcher")
st.caption("TF-IDF similarity, skill gap analysis, and Claim Check")

col1, col2 = st.columns(2)
with col1:
    uploaded_pdf = st.file_uploader("Upload Resume (PDF)", type=["pdf"])
with col2:
    jd_text = st.text_area("Paste Job Description", height=180)

if st.button("Analyze Match", type="primary"):
    if not uploaded_pdf or not jd_text.strip():
        st.warning("Please upload a PDF resume and paste a job description.")
    else:
        resume_text = extract_pdf_text(uploaded_pdf)
        result = analyze_match(resume_text, jd_text)

        st.metric("Match Score", f"{result['score']}%")

        c1, c2, c3 = st.columns(3)
        with c1:
            st.subheader("Matched Skills")
            st.write(result["matched"] or ["None"])
        with c2:
            st.subheader("Missing Skills")
            st.write(result["missing"] or ["None"])
        with c3:
            st.subheader("Claim Check (Unverified)")
            st.write(result["unverified_claims"] or ["All claims look backed"])

import streamlit as st
from matcher import analyze_match, extract_pdf_text

st.set_page_config(page_title="SkillGap", layout="wide")

st.title("SkillGap — Resume & JD Matcher")
st.caption("TF-IDF similarity, skill gap analysis, and Claim Check")

col_left, col_right = st.columns(2)
with col_left:
    uploaded_pdf = st.file_uploader("Upload Resume (PDF)", type=["pdf"])
with col_right:
    jd_text = st.text_area("Paste Job Description", height=220)

if st.button("Analyze Match", type="primary"):
    if not uploaded_pdf or not jd_text.strip():
        st.warning("Please upload a resume PDF and paste a job description first.")
    else:
        resume_text = extract_pdf_text(uploaded_pdf)
        if not resume_text.strip():
            st.error("Could not extract text from that PDF.")
        else:
            result = analyze_match(resume_text, jd_text)
            score = float(result.get("score", 0.0))
            matched = result.get("matched", [])
            missing = result.get("missing", [])
            unverified = result.get("unverified_claims", [])

            st.divider()
            st.metric("Match Score", f"{score:.1f}%")
            st.progress(min(max(score / 100.0, 0.0), 1.0))

            c1, c2 = st.columns(2)
            with c1:
                st.subheader("Matched Skills")
                if matched:
                    st.markdown("\n".join(f"- {skill}" for skill in matched))
                else:
                    st.info("No matched skills found.")

            with c2:
                st.subheader("Missing Skills")
                if missing:
                    st.markdown("\n".join(f"- {skill}" for skill in missing))
                else:
                    st.success("No missing skills flagged.")

            st.subheader("Claim Check (Unverified)")
            if unverified:
                for skill in unverified:
                    st.warning(f"{skill} — not found near Projects/Experience/Certifications")
            else:
                st.success("All claims look backed.")

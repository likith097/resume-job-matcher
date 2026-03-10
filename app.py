import streamlit as st
st.markdown(
"""
This tool analyzes how well a resume matches a job description by comparing
skills and computing text similarity using TF-IDF.
"""
)
import streamlit as st
from utils import extract_text_from_pdf, extract_skills, compute_similarity, missing_skills

st.set_page_config(page_title="Resume Analyzer + Job Matcher", layout="wide")

st.title("Resume Analyzer + Job Matcher")
st.caption("Compare a resume against a job description and identify skill gaps.")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Resume")
    resume_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])
    resume_text = st.text_area("Or paste resume text", height=250)

with col2:
    st.subheader("Job Description")
    jd_text = st.text_area("Paste Job Description", height=350)

if st.button("Analyze Match", use_container_width=True):
    if resume_file:
        resume = extract_text_from_pdf(resume_file)
    else:
        resume = resume_text.strip()

    if not resume or not jd_text.strip():
        st.warning("Please provide both resume and job description.")
    else:
        resume_skills = extract_skills(resume)
        jd_skills = extract_skills(jd_text)
        score = compute_similarity(resume, jd_text)
        missing = missing_skills(resume_skills, jd_skills)

        st.metric("Match Score", f"{score}%")
        st.progress(int(score))

        c1, c2 = st.columns(2)

        with c1:
            st.subheader("Resume Skills")
            if resume_skills:
               st.write(", ".join(resume_skills))
            else:
              st.write("No skills detected.")

        with c2:
            st.subheader("Job Description Skills")
            st.write(jd_skills if jd_skills else "No skills detected.")

        st.subheader("Missing Skills")
        if missing:
            st.error(", ".join(missing))
        else:
          st.success("No major missing skills found.")

        st.subheader("Suggestions")
        suggestions = []

        if missing:
            suggestions.append(f"Add these keywords where truthful and relevant: {', '.join(missing[:5])}.")
        suggestions.append("Use measurable achievements in experience bullets.")
        suggestions.append("Place a clear Skills section near the top.")
        suggestions.append("Tailor your resume summary to match the job description.")
        suggestions.append("Mention projects that prove the required skills.")

        for i, s in enumerate(suggestions, start=1):
            st.write(f"{i}. {s}")
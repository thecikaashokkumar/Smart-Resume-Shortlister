# app.py

import streamlit as st
from model import calculate_match, extract_keywords
from utils import extract_text_from_pdf

st.set_page_config(page_title="Smart Resume Shortlister")

st.title("📄 Smart Resume Shortlisting System")

st.write("Upload a resume and paste the job description to check match score.")

uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])
job_description = st.text_area("Paste Job Description Here")

if st.button("Analyze Resume"):
    if uploaded_file is not None and job_description != "":
        resume_text = extract_text_from_pdf(uploaded_file)

        score = calculate_match(resume_text, job_description)

        st.subheader("🔍 Matching Score")
        st.success(f"{score}% Match")

        resume_keywords = extract_keywords(resume_text)
        jd_keywords = extract_keywords(job_description)

        st.subheader("📌 Resume Keywords")
        st.write(", ".join(resume_keywords))

        st.subheader("📌 Job Description Keywords")
        st.write(", ".join(jd_keywords))

    else:
        st.warning("Please upload resume and enter job description.")
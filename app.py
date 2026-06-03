import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from resume_parser import extract_text
from skill_extractor import extract_skills
from ats_engine import ats_score
from matcher import match

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="AI Resume ATS", layout="wide")

# ---------------- UI ----------------
st.title("🧠 AI Resume Intelligence Dashboard")
st.write("---")

# ---------------- UPLOAD ----------------
uploaded_file = st.file_uploader("Upload Resume PDF", type=["pdf"])

# default safe variable
results = []

# ---------------- MAIN LOGIC ----------------
if uploaded_file:

    # Resume processing
    resume_text = extract_text(uploaded_file)
    skills = extract_skills(resume_text)
    score = ats_score(resume_text, skills)

    # Dashboard
    col1, col2, col3 = st.columns(3)

    with col1:
        st.subheader("🧠 Skills Found")
        st.success(skills)

    with col2:
        st.subheader("🎯 ATS Score")
        st.metric("Score", f"{score}/100")

    with col3:
        st.subheader("📊 Status")
        if score > 70:
            st.success("Strong Resume 💪")
        elif score > 40:
            st.warning("Average Resume ⚠")
        else:
            st.error("Weak Resume ❌")

    st.write("---")

    # ---------------- JOB MATCHING ----------------
    job_data = pd.read_csv("data/jobs.csv")

    results = []

    for _, row in job_data.iterrows():
        match_score = match(resume_text, row["description"])
        results.append((row["job_title"], match_score))

# ---------------- SAFE DISPLAY (OUTSIDE BUT SAFE) ----------------
st.subheader("💼 Job Matching Results")

if results:

    results = [(j, max(s, 1)) for j, s in results]

    results = sorted(results, key=lambda x: x[1], reverse=True)

    jobs = [r[0] for r in results]
    scores = [r[1] for r in results]

    fig, ax = plt.subplots()
    ax.barh(jobs, scores, color="green")
    ax.set_xlabel("Match %")

    st.pyplot(fig)

else:
    st.warning("Upload a resume to see job matches")
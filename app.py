import streamlit as st
from pdfloader import load_pdf
from preprocess import preprocess_text
from skills import extract_skills
from jd_skill import skill_comparison

st.set_page_config(page_title="Resume Skill Matcher", layout="centered")

st.title("📄 Resume & Job Description Skill Matcher")

# Upload Resume
st.header("Upload Resume (PDF)")
uploaded_file = st.file_uploader("Choose a PDF file", type="pdf")

# Job Description
st.header("Job Description")
job_description = st.text_area("Paste the job description here")

# Compare Button
if st.button("Compare Skills"):
    if not uploaded_file:
        st.warning("Please upload a resume PDF.")
        st.stop()

    if not job_description.strip():
        st.warning("Please enter a job description.")
        st.stop()

    # Load & preprocess resume
    extracted_text = load_pdf(uploaded_file)
    tokens = preprocess_text(extracted_text)
    resume_skills = extract_skills(tokens)

    # Compare skills
    results = skill_comparison(resume_skills, job_description)

    st.header("📊 Skill Match Results")

    for category, data in results.items():
        if category == "overall_skill_percentage":
            st.subheader(f"✅ Overall Skill Match: **{data:.2f}%**")
            continue

        st.markdown(f"### {category.replace('_', ' ').title()}")

        st.write("**Required Skills:**", ", ".join(data["required_skills"]) or "None")
        st.write("**Resume Skills:**", ", ".join(data["resume_skills"]) or "None")
        st.write("**Matched Skills:**", ", ".join(data["matched_skills"]) or "None")

        st.progress(min(int(data["skill_percentage"]), 100))
        st.write(f"Match Percentage: **{data['skill_percentage']:.2f}%**")

        st.divider()

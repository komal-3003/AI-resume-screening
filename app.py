
# =========================
# IMPORTS
# =========================
import streamlit as st
import tempfile

from resume_parser import extract_text_from_pdf
from text_cleaner import clean_text
from skill_extractor import extract_skills
from ai_matcher import get_similarity_score
from skill_analyzer import find_missing_skills

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(
    page_title="AI Resume Screening System",
    page_icon="📄",
    layout="wide"
)

# =========================
# SESSION STATE INIT
# =========================
if "matched_skills" not in st.session_state:
    st.session_state.matched_skills = []
if "missing_skills" not in st.session_state:
    st.session_state.missing_skills = []
if "ats_score" not in st.session_state:
    st.session_state.ats_score = 0
if "ai_score" not in st.session_state:
    st.session_state.ai_score = 0
if "job_skills" not in st.session_state:
    st.session_state.job_skills = []

# =========================
# SIDEBAR
# =========================
st.sidebar.title("📊 AI ATS System")
st.sidebar.write("Built using NLP + AI Models")

st.sidebar.markdown("### Features")
st.sidebar.write("✔ ATS Score")
st.sidebar.write("✔ AI Match Score")
st.sidebar.write("✔ Skill Gap Detection")
st.sidebar.write("✔ Recommendation Engine")

# =========================
# HEADER
# =========================
st.title("📄 AI Resume Screening Dashboard")
st.write("Upload resume and job description to analyze match quality")

# =========================
# UPLOAD SECTION
# =========================
col1, col2 = st.columns(2)

with col1:
    resume_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

with col2:
    job_file = st.file_uploader("Upload Job Description (TXT)", type=["txt"])

# =========================
# ANALYZE BUTTON
# =========================
if st.button("🚀 Analyze Resume"):

    if resume_file is None or job_file is None:
        st.error("Please upload both files")
        st.stop()

    progress = st.progress(0)
    status = st.empty()

    # STEP 1
    status.text("Loading resume...")
    progress.progress(10)

    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as temp_pdf:
        temp_pdf.write(resume_file.getbuffer())
        pdf_path = temp_pdf.name

    # STEP 2
    status.text("Extracting text...")
    progress.progress(30)

    resume_text = extract_text_from_pdf(pdf_path)
    job_text = job_file.read().decode("utf-8")

    # STEP 3
    status.text("Cleaning text...")
    progress.progress(45)

    resume_text = clean_text(resume_text)
    job_text = clean_text(job_text)

    # STEP 4
    status.text("Extracting skills...")
    progress.progress(65)

    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_text)

    matched_skills = list(set(resume_skills) & set(job_skills))
    missing_skills = find_missing_skills(resume_skills, job_skills)

    # STEP 5
    status.text("Calculating ATS score...")
    progress.progress(80)

    ats_score = (len(matched_skills) / max(len(job_skills), 1)) * 100

    # STEP 6
    status.text("Running AI model...")
    progress.progress(95)

    ai_score = get_similarity_score(resume_text, job_text)

    progress.progress(100)
    status.text("Completed!")

    # SAVE STATE
    st.session_state.matched_skills = matched_skills
    st.session_state.missing_skills = missing_skills
    st.session_state.ats_score = ats_score
    st.session_state.ai_score = ai_score
    st.session_state.job_skills = job_skills

    st.success("Analysis Completed 🚀")

# =========================
# LOAD STATE
# =========================
matched_skills = st.session_state.matched_skills
missing_skills = st.session_state.missing_skills
ats_score = st.session_state.ats_score
ai_score = st.session_state.ai_score
job_skills = st.session_state.job_skills

# =========================
# SHOW DASHBOARD ONLY IF DATA EXISTS
# =========================
if matched_skills or missing_skills:

    # =========================
    # METRICS
    # =========================
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("ATS Score", f"{ats_score:.2f}%")
        st.progress(int(ats_score))

    with col2:
        st.metric("AI Match Score", f"{ai_score * 100:.2f}%")
        st.progress(int(ai_score * 100))

    with col3:
        skill_match = (len(matched_skills) / max(len(job_skills), 1)) * 100
        st.metric("Skill Match", f"{skill_match:.2f}%")
        st.progress(int(skill_match))

    # =========================
    # SKILL ANALYSIS (FIXED UI)
    # =========================
    st.markdown("## 🧠 Skill Analysis")

    col1, col2 = st.columns(2)

    # MATCHED
    with col1:
        st.markdown("### ✅ Matched Skills")

        if matched_skills:
            st.success("Skills found in resume")
            st.write(", ".join(matched_skills))
        else:
            st.warning("No matched skills found")

    # MISSING
    with col2:
        st.markdown("### ❌ Missing Skills")

        if missing_skills:
            st.error("Skill gaps identified")
            st.write(", ".join(missing_skills))
        else:
            st.success("No missing skills 🎉")

    # =========================
    # RECOMMENDATION
    # =========================
    st.markdown("## 💼 Recommendation Engine")

    if ats_score >= 75:
        st.success("🔥 Strong Match — Recommended for Interview")
    elif ats_score >= 50:
        st.warning("⚠️ Moderate Match — Needs Review")
    else:
        st.error("❌ Weak Match — Not Recommended")

    # =========================
    # INSIGHTS
    # =========================
    st.markdown("## 📊 Insights")

    st.info(f"""
    • Total Job Skills: {len(job_skills)}  
    • Matched Skills: {len(matched_skills)}  
    • Missing Skills: {len(missing_skills)}  
    • AI Score: {ai_score:.2f}
    """)
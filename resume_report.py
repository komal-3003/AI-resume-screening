from resume_parser import extract_text_from_pdf
from text_cleaner import clean_text
from skill_extractor import extract_skills
from job_parser import read_job_description
from ai_matcher import get_similarity_score
from skill_analyzer import find_missing_skills

# -----------------------------
# Resume Processing
# -----------------------------

resume_text = extract_text_from_pdf(
    "resumes/Komal_A_Resume.pdf"
)

resume_text = clean_text(resume_text)

resume_skills = extract_skills(
    resume_text
)

# -----------------------------
# Job Description Processing
# -----------------------------

job_text = read_job_description(
    "jobs/job_description.txt"
)

job_text = clean_text(job_text)

job_skills = extract_skills(
    job_text
)

# -----------------------------
# ATS Score
# -----------------------------

matched_skills = list(
    set(resume_skills) &
    set(job_skills)
)

if len(job_skills) > 0:
    ats_score = (
        len(matched_skills)
        /
        len(job_skills)
    ) * 100
else:
    ats_score = 0

# -----------------------------
# AI Score
# -----------------------------

ai_score = get_similarity_score(
    resume_text,
    job_text
)

# -----------------------------
# Missing Skills
# -----------------------------

missing_skills = find_missing_skills(
    resume_skills,
    job_skills
)

# -----------------------------
# Report
# -----------------------------

print("\n==============================")
print(" AI RESUME SCREENING REPORT ")
print("==============================")

print("\nResume Skills:")
print(resume_skills)

print("\nJob Skills:")
print(job_skills)

print("\nMatched Skills:")
print(matched_skills)

print("\nMissing Skills:")
print(missing_skills)

print(f"\nATS Score: {ats_score:.2f}%")

print(
    f"AI Match Score: "
    f"{ai_score*100:.2f}%"
)
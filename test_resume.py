from resume_parser import extract_text_from_pdf
from text_cleaner import clean_text
from skill_extractor import extract_skills
from job_parser import read_job_description

# -------------------------
# Resume Processing
# -------------------------

resume_path = "resumes/Komal_A_Resume.pdf"

resume_text = extract_text_from_pdf(resume_path)
resume_text = clean_text(resume_text)

resume_skills = extract_skills(resume_text)

# -------------------------
# Job Description Processing
# -------------------------

job_text = read_job_description("jobs/job_description.txt")
job_text = clean_text(job_text)

job_skills = extract_skills(job_text)

# -------------------------
# ATS Score Calculation
# -------------------------

matched_skills = list(set(resume_skills) & set(job_skills))

if len(job_skills) > 0:
    ats_score = (len(matched_skills) / len(job_skills)) * 100
else:
    ats_score = 0

# -------------------------
# Results
# -------------------------

print("\n===== RESUME SKILLS =====")
print(resume_skills)

print("\n===== JOB SKILLS =====")
print(job_skills)

print("\n===== MATCHED SKILLS =====")
print(matched_skills)

print(f"\nATS SCORE: {ats_score:.2f}%")
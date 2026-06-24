from resume_parser import extract_text_from_pdf
from text_cleaner import clean_text
from job_parser import read_job_description
from ai_matcher import get_similarity_score

# Resume
resume_text = extract_text_from_pdf(
    "resumes/Komal_A_Resume.pdf"
)

resume_text = clean_text(resume_text)

# Job Description
job_text = read_job_description(
    "jobs/job_description.txt"
)

job_text = clean_text(job_text)

# AI Matching
score = get_similarity_score(
    resume_text,
    job_text
)

print(f"\nAI MATCH SCORE: {score:.4f}")
print(f"AI MATCH PERCENTAGE: {score*100:.2f}%")
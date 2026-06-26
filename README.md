# AI Resume Screening System: NLP-Based Resume Analyzer
## Project Objective

The objective of this project is to build an intelligent AI-powered Resume Screening System that automatically evaluates a candidate's resume against a job description. The system combines traditional Applicant Tracking System (ATS) techniques with Transformer-based Natural Language Processing (NLP) models to generate ATS scores, semantic similarity scores, matched skills, missing skills, and a comprehensive resume screening report.

## Project Description

This project is an interactive resume screening application built using Streamlit and Python. It enables recruiters and job seekers to upload a resume in PDF format along with a job description and receive an automated analysis of how well the resume aligns with the job requirements.

The system extracts text from the uploaded resume, cleans and processes the content, identifies technical skills, performs keyword-based ATS matching, and evaluates semantic similarity using a pre-trained Sentence Transformer model.

The application provides detailed insights including:

- ATS Score (Keyword Matching)
- AI Match Score (Semantic Similarity)
- Matched Skills
- Missing Skills
- Resume Screening Report

The user interface is designed to be simple, responsive, and informative, making resume evaluation fast and efficient.

## Key Performance Indicators (KPIs)
- ATS Keyword Matching Accuracy
- AI Semantic Match Score
- Resume Processing Time
- Skill Extraction Accuracy
- Missing Skill Detection Accuracy
- Resume Parsing Success Rate
- Resume Screening Response Time

## Additional metrics include:

- Number of resumes analyzed
- Job description processing accuracy
- Cosine similarity performance
- Resume parsing success rate
- Skill coverage across job descriptions
## Technologies Used
## Frontend
-Streamlit
## Backend
-Python
## NLP Libraries
-Sentence Transformers
- Hugging Face Transformers
- PDFPlumber
- Regular Expressions (Regex)
## AI Model
- all-MiniLM-L6-v2
## Machine Learning Concepts
- Text Embeddings
- Semantic Similarity
- Cosine Similarity
- Skill Extraction
- Natural Language Processing (NLP)
## Project Process
1. Resume Upload

Users upload their resume in PDF format for analysis.

Supported input includes:
- Professional resumes
- Student resumes
- Technical resumes
- Experienced candidate resumes
2. Resume Parsing

The uploaded resume is processed using PDFPlumber, extracting all readable text from each page while preserving the document's content.

3. Text Cleaning

The extracted text is preprocessed before analysis by:

- Converting text to lowercase
- Removing special characters
- Eliminating unnecessary spaces
- Standardizing formatting

This ensures accurate keyword matching and semantic analysis.

4. Skill Extraction

Technical skills are extracted from both the resume and job description using a predefined skills database.

Example skills include:

- Python
- Java
- SQL
- React
- JavaScript
- HTML
- CSS
- Git
- GitHub
- Machine Learning
- NLP
- TensorFlow
- MySQL
- PHP
- FastAPI
5. Job Description Processing

The uploaded job description is parsed and cleaned to prepare it for keyword extraction and semantic comparison with the resume.

6. ATS Score Calculation

The system compares extracted resume skills with required job skills to calculate a keyword-based ATS score.

The score reflects how well the resume satisfies the required technical skills for the job.

7. Missing Skill Analysis

The application identifies skills that appear in the job description but are absent from the candidate's resume.

This helps users understand which competencies they should acquire or highlight to improve their resume.

8. AI Semantic Matching

Beyond keyword matching, the system evaluates the overall relevance of the resume using Sentence Transformers.

The all-MiniLM-L6-v2 model converts both the resume and job description into vector embeddings, and Cosine Similarity is used to compute an AI Match Score.

This enables the system to recognize semantic relationships even when different wording is used.

9. Resume Screening Report

The final report provides a comprehensive evaluation, including:

- Resume Skills
- Job Skills
- Matched Skills
- Missing Skills
- ATS Score
- AI Match Score

This enables recruiters and candidates to quickly assess resume-job compatibility.

## Project Insights
- Combining ATS keyword matching with AI semantic analysis provides more reliable resume evaluation.
- Sentence Transformers capture contextual meaning beyond simple keyword comparison.
- Automated skill extraction simplifies recruiter workflows.
- Missing skill analysis helps candidates optimize resumes for specific job roles.
- Streamlit enables rapid development of an interactive resume screening dashboard.

## Conclusion

This project demonstrates how traditional Applicant Tracking System (ATS) techniques can be enhanced with modern Natural Language Processing and Transformer-based AI models to automate resume screening. By combining keyword matching, semantic similarity, skill extraction, and interactive visualization, the system provides recruiters with faster candidate evaluation while helping job seekers optimize their resumes for better job compatibility.

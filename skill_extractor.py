def extract_skills(text):

    skills_db = [
        "python",
        "java",
        "c",
        "c++",
        "sql",
        "mysql",
        "html",
        "css",
        "javascript",
        "react",
        "nodejs",
        "php",
        "bootstrap",
        "machine learning",
        "deep learning",
        "artificial intelligence",
        "tensorflow",
        "pytorch",
        "nlp",
        "data science",
        "fastapi",
        "flask",
        "git",
        "github",
        "docker",
        "aws"
    ]

    found_skills = []

    for skill in skills_db:
        if skill.lower() in text.lower():
            found_skills.append(skill)

    return sorted(list(set(found_skills)))
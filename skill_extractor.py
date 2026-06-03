skills_db = [
    "python","sql","excel","machine learning",
    "deep learning","tensorflow","nlp",
    "django","flask","pandas","git"
]

def extract_skills(text):
    return [skill for skill in skills_db if skill in text]
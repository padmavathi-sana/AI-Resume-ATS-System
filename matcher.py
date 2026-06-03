from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def match(resume, job):
    if not resume or not job:
        return 0

    tfidf = TfidfVectorizer(stop_words="english")

    matrix = tfidf.fit_transform([resume, job])

    score = cosine_similarity(matrix[0:1], matrix[1:2])[0][0]

    return round(float(score) * 100, 2)
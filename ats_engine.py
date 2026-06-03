def ats_score(text, skills):
    score = len(skills) * 10

    if "project" in text:
        score += 10
    if "experience" in text:
        score += 10
    if "education" in text:
        score += 5

    return min(score, 100)
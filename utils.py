import re
from PyPDF2 import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

COMMON_SKILLS = [
    "python","java","sql","javascript","html","css","react","node",
    "fastapi","flask","django","streamlit","pandas","numpy",
    "scikit-learn","tensorflow","pytorch","machine learning",
    "deep learning","nlp","docker","aws","git","github",
    "mongodb","postgresql","mysql"
]


def extract_text_from_pdf(pdf_file):
    reader = PdfReader(pdf_file)
    text = ""

    for page in reader.pages:
        t = page.extract_text()
        if t:
            text += t

    return text


def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-z0-9\s]', ' ', text)
    return text


def extract_skills(text):
    text = clean_text(text)
    found = []

    for skill in COMMON_SKILLS:
        if skill in text:
            found.append(skill)

    return list(set(found))


def compute_similarity(resume, jd):
    vectorizer = TfidfVectorizer(stop_words="english")

    tfidf = vectorizer.fit_transform([resume, jd])

    score = cosine_similarity(tfidf[0:1], tfidf[1:2])[0][0]

    return round(score * 100, 2)


def missing_skills(resume_skills, jd_skills):
    return list(set(jd_skills) - set(resume_skills))
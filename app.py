import streamlit as st
import pickle
import re
import PyPDF2

# LOADING SAVED FILES

model = pickle.load(open("model.pkl", "rb"))

tfidf = pickle.load(open("vectorizer.pkl", "rb"))

le = pickle.load(open("label_encoder.pkl", "rb"))


# SKILLS LIST

skills = [
    "python",
    "sql",
    "machine learning",
    "deep learning",
    "pandas",
    "numpy",
    "excel",
    "tableau",
    "power bi",
    "tensorflow",
    "communication",
    "leadership"
]
# CLEAN TEXT FUNCTION

def clean_text(text):

    text = str(text)

    text = re.sub(r'http\S+', ' ', text)

    text = re.sub(r'[^a-zA-Z]', ' ', text)

    text = text.lower()

    text = re.sub(r'\s+', ' ', text).strip()

    return text

# PREDICTION FUNCTION

def predict_role(resume_text):

    cleaned = clean_text(resume_text)

    vector = tfidf.transform([cleaned])

    prediction = model.predict(vector)

    return le.inverse_transform(prediction)[0]

# SKILL EXTRACTION FUNCTION

def extract_skills(text):

    text = text.lower()

    found_skills = []

    for skill in skills:

        if skill in text:

            found_skills.append(skill)

    return found_skills
# ATS SCORE FUNCTION

def calculate_ats_score(found_skills):

    total_skills = len(skills)

    matched = len(found_skills)

    score = (matched / total_skills) * 100

    return round(score, 2)


# PDF TEXT EXTRACTION

def extract_text_from_pdf(uploaded_file):

    text = ""

    pdf_reader = PyPDF2.PdfReader(uploaded_file)

    for page in pdf_reader.pages:

        extracted = page.extract_text()

        if extracted:

            text += extracted

    return text
# PAGE making now

st.set_page_config(
    page_title="AI Resume Screening",
    page_icon="📄",
    layout="centered"
)
# CUSTOM CSS
st.markdown("""
<style>

body {
    background-color: #0E1117;
    color: white;
}

.stButton button {
    background-color: red;
    color: white;
    border-radius: 10px;
    height: 3em;
    width: 100%;
}

</style>
""", unsafe_allow_html=True)

# TITLE

st.markdown(
    "<h1 style='text-align: center;'>📄 AI Resume Analyzer</h1>",
    unsafe_allow_html=True
)

st.write(
    "Upload your resume PDF and let AI analyze it."
)
# FILE UPLOADER
uploaded_file = st.file_uploader(
    "Upload Resume PDF",
    type=["pdf"]
)
# MAIN APP LOGIC

if uploaded_file is not None:

    resume_text = extract_text_from_pdf(uploaded_file)

    st.subheader("Extracted Resume Text")

    st.write(resume_text[:1000])

    if st.button("Analyze Resume"):

        with st.spinner("Analyzing Resume..."):

            # Predict Role
            result = predict_role(resume_text)

            # Extract Skills
            found_skills = extract_skills(resume_text)

            # ATS Score
            score = calculate_ats_score(found_skills)

        st.success(f"Predicted Category: {result}")

        st.subheader("Detected Skills")

        st.write(found_skills)

        st.subheader("ATS Score")

        st.progress(int(score))

        st.write(f"{score}% Match")

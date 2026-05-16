# 📄 AI Resume Analyzer & ATS Score Predictor

[![Python](https://img.shields.io/badge/-Python-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![Streamlit](https://img.shields.io/badge/-Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)](https://streamlit.io)
[![Scikit-Learn](https://img.shields.io/badge/-Scikit--Learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white)](https://scikit-learn.org)
[![PyPDF2](https://img.shields.io/badge/-PyPDF2-3C3C3C?style=flat-square&logo=adobeacrobatreader&logoColor=white)](https://pypdf2.readthedocs.io)
[![Jupyter](https://img.shields.io/badge/-Jupyter-F37626?style=flat-square&logo=jupyter&logoColor=white)](https://jupyter.org)

> Upload your resume PDF and let AI tell you what role you're suited for — plus how well you'd score in an Applicant Tracking System. 🤖

---

## 🚀 What It Does

This is a **Streamlit web app** powered by a trained machine learning model that:

- 📂 **Accepts resume PDFs** and extracts all text automatically
- 🎯 **Predicts your job category** (e.g. Data Scientist, Web Developer, HR, etc.) using a TF-IDF + ML classifier
- 🔍 **Detects key skills** from your resume (Python, SQL, Machine Learning, TensorFlow, and more)
- 📊 **Calculates an ATS Score** — showing how well your resume matches common job requirements as a percentage

---

## 🛠️ Tech Stack

| Layer | Tools Used |
|---|---|
| **Frontend / UI** | Streamlit |
| **ML Model** | Scikit-Learn (TF-IDF + Classifier) |
| **PDF Parsing** | PyPDF2 |
| **Data** | Resume.csv (multi-category labeled dataset) |
| **Serialization** | Pickle (model, vectorizer, label encoder) |
| **Language** | Python |

---

## 📁 Project Structure

```
Resume-Analyzer-ATS-Score-Predictor/
│
├── app.py                  # Main Streamlit app
├── model.pkl               # Trained ML model
├── vectorizer.pkl          # TF-IDF vectorizer
├── label_encoder.pkl       # Label encoder for job categories
├── Resume.csv              # Training dataset
├── Untitled.ipynb          # Model training notebook
├── requirements.txt        # Dependencies
└── README.md
```

---

## ⚙️ How to Run Locally

**1. Clone the repo**
```bash
git clone https://github.com/Ammarahmed-git/Resume-Analyzer-ATS-Score-Predictor.git
cd Resume-Analyzer-ATS-Score-Predictor
```

**2. Install dependencies**
```bash
pip install streamlit PyPDF2 scikit-learn
```

**3. Run the app**
```bash
streamlit run app.py
```

**4. Open your browser** at `http://localhost:8501`, upload a resume PDF, and hit **Analyze Resume**. 🎉

---

## 🧠 How the Model Works

1. Resume text is cleaned — URLs and special characters are stripped, everything lowercased
2. Text is transformed using a **TF-IDF vectorizer** trained on labeled resume data
3. A **classification model** predicts the most suitable job category
4. A **skill extractor** scans for 12 key tech/soft skills
5. The **ATS score** is calculated as the percentage of matched skills out of total tracked skills

---

## 🔍 Skills Tracked

`Python` · `SQL` · `Machine Learning` · `Deep Learning` · `Pandas` · `NumPy` · `Excel` · `Tableau` · `Power BI` · `TensorFlow` · `Communication` · `Leadership`

---

## 📫 Connect with Me

[![LinkedIn](https://img.shields.io/badge/-LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://pk.linkedin.com/in/ammar-ahmed-1606a1242)
[![GitHub](https://img.shields.io/badge/-GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Ammarahmed-git)
[![Gmail](https://img.shields.io/badge/-Gmail-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:Innoxentammar27@gmail.com)

---

*Part of my AI/ML learning journey — always building, always leveling up.* 🚀

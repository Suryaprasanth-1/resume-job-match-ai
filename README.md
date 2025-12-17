# Resume Analyzer & Job Match Engine

An NLP-based system that evaluates how well a resume aligns with a job description by computing semantic similarity scores and providing explainable keyword overlap.

This project focuses on **reliable, interpretable matching**, avoiding black-box decisions and ensuring that similarity scores are supported by clear evidence.

---

## 🚀 Features

- **Resume–Job Similarity Scoring**
  - Uses TF-IDF vectorization and cosine similarity to quantify alignment.
- **Explainable Matching**
  - Returns overlapping keywords between resume and job description to justify the score.
- **Input Validation**
  - Rejects insufficient or low-quality inputs to prevent misleading results.
- **Production-style API**
  - Clean REST API built with FastAPI.

---

## 🧠 How It Works

1. **Text Validation**
   - Ensures both resume and job description meet minimum length requirements.
2. **Vectorization**
   - Converts text into TF-IDF vectors.
3. **Similarity Computation**
   - Calculates cosine similarity as a match score.
4. **Explainability Layer**
   - Extracts overlapping keywords to explain the score.

---

## 🛠 Tech Stack

- **Backend:** FastAPI (Python)
- **NLP:** TF-IDF (Scikit-learn)
- **Similarity Metric:** Cosine Similarity
- **Validation:** Pydantic
- **Deployment:** Local or containerized

---

## 📁 Project Structure


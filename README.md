<div align="center">

# 🏥 MediSense Pro
### AI-Powered Multi-Disease Diagnosis & Health Management Platform

[![Python](https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-FF4B4B?style=for-the-badge&logo=streamlit)](https://streamlit.io)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-1.4.2-F7931E?style=for-the-badge&logo=scikit-learn)](https://scikit-learn.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

**VIT Capstone Project · SWE1904 · R. Divya (21MIS0261)**  
*Guide: Prof. Benjula Anbu Malar M B*

</div>

---

## 🧠 What is MediSense Pro?

MediSense Pro is an educational health screening app. It screens for diabetes, heart disease and Parkinson's with ML models, checks kidney, thyroid and general symptoms with rules, offers an AI chat, tracks health trends and keeps family records.

> ⚠️ A student prototype, not a medical device. It does not diagnose.

Built with real ML models trained on clinical datasets, integrated with **Groq-hosted GPT-OSS 120B** for conversational AI and **Google Gemini Vision** for photo-based symptom analysis.

---

## ✨ Features

| Module | Description | AI/ML Used |
|---|---|---|
| 🩸 **Diabetes Screener** | Home + clinical ML prediction with glucose trends | SVM |
| ❤️ **Heart Disease** | Emergency triage + Cleveland dataset ML model | K-Nearest Neighbours |
| 🧠 **Parkinson's** | Voice analysis + symptom screener + clinical ML | Random Forest |
| 🫘 **Kidney Disease** | CKD-EPI eGFR calculator + symptom screener | Rule-based |
| 🦋 **Thyroid** | Hypo vs Hyperthyroid screener + TSH interpreter | Rule-based |
| 🤖 **AI Doctor Chat** | Real-time consultation (GPT-OSS 120B via Groq) | LLM |
| 📸 **Visual Diagnosis** | Photo symptom analysis | Gemini Vision |
| 📊 **Health Analytics** | Trend charts, risk scores, history | — |
| 👨‍👩‍👧 **Family Vault** | Multi-member health profile management | — |
| 💊 **Medicine Reminder** | Drug schedule + interaction checker | — |
| 🏥 **Hospital Locator** | Nearest hospitals by city & speciality | — |
| 📄 **Prescription Card** | Printable PDF referral generator | ReportLab |
| 🔬 **General Diagnosis** | Symptom-based differential diagnosis engine | Rule-based NLP |
| ⚖️ **BMI Calculator** | BMI + body composition analyser | — |

---

## 🛠️ Tech Stack

```
Frontend    →  Streamlit (multi-page app, custom CSS)
ML Models   →  scikit-learn pipelines (SVM, KNN, Random Forest)
Generative  →  Groq API (GPT-OSS 120B) · Google Gemini Vision API
Database    →  SQLite (via custom ORM in utils/database.py)
PDF         →  ReportLab
Language    →  Python 3.10+
```

---

## 📁 Project Structure

```
medisense_pro/
├── app.py                    # Main app · auth · navigation
├── config.py                 # Project metadata
├── requirements.txt
├── train_models_complete.py  # Model training script
├── .streamlit/
│   └── config.toml           # Streamlit theme config
├── pages/                    # One file per feature
│   ├── diabetes.py
│   ├── heart.py
│   ├── parkinsons.py
│   ├── kidney.py
│   ├── thyroid.py
│   ├── ai_chat.py
│   ├── photo_diagnosis.py
│   ├── analytics.py
│   ├── dashboard.py
│   ├── family_vault.py
│   ├── medicine_reminder.py
│   ├── hospital_locator.py
│   ├── prescription.py
│   ├── health_report_card.py
│   └── ...
├── utils/
│   ├── database.py           # SQLite CRUD layer
│   └── diagnosis_engine.py   # Rule-based engine
├── models/                   # Trained ML models (.sav)
└── datasets/                 # Clinical training datasets (CSV)
```

---

## ⚙️ Run Locally

### 1. Clone the repo
```bash
git clone https://github.com/divyarvit/MediSense-Pro.git
cd MediSense-Pro
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Add your API keys
Create `.streamlit/secrets.toml`:
```toml
GROQ_KEY   = "your-groq-api-key"
GEMINI_KEY = "your-gemini-api-key"
```
> ⚠️ `secrets.toml` is in `.gitignore` — it will never be committed.

Get free keys here:
- Groq: https://console.groq.com
- Gemini: https://aistudio.google.com/app/apikey

### 4. Run the app
```bash
streamlit run app.py
```

### Demo Login
Username `demo`, password `demo123` (created automatically on first run).

The doctor portal is off until you set `DOCTOR_USER` and `DOCTOR_PASSWORD` in `secrets.toml`.

---

## 🤖 ML Models

| Disease | Algorithm | How it was tested | Accuracy | Disease recall | ROC-AUC |
|---|---|---|---|---|---|
| Diabetes (Pima, 768 rows) | SVM | 20% held out | 72.7% | 72.2% | 0.81 |
| Heart disease (Cleveland, 302 rows) | KNN | 20% held out | 82.0% | 78.6% | 0.87 |
| Parkinson's (UCI voice, 195 recordings, 32 people) | Random Forest | 5-fold, split by person | 76.4% | 86.4% | 0.81 |

Five algorithms are compared by cross-validated balanced accuracy. Re-train with `python train_models_complete.py`.

### Limitations
- The datasets are small and narrow (the Pima data covers only women of one community).
- The Parkinson's model is weak: it recognises fewer than half of healthy people (45.8%), and guessing "Parkinson's" every time would already score 75.4%.
- Voice features taken from uploaded audio only approximate the clinical PRAAT measurements.
- The "Why this result" panel uses hand-set clinical thresholds. It does not read the model's internals.
- `MediSense_Model_Training_Enhanced.ipynb` is the earlier exploration. The script above produces the models the app uses.

---

## ☁️ Deploy on Streamlit Cloud (Free)

1. Push this repo to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io) and connect your GitHub
3. Select `app.py` as the entry point
4. Add `GROQ_KEY` and `GEMINI_KEY` (and the doctor login, if wanted) in the **Secrets** tab
5. Click **Deploy** — your app is live! 🎉

---

## 👩‍💻 Author

**R. Divya** · 21MIS0261  
B.Tech Software Engineering · VIT University  
Capstone Project — SWE1904  
Guide: Prof. Benjula Anbu Malar M B

[![GitHub](https://img.shields.io/badge/GitHub-Follow-181717?style=flat&logo=github)](https://github.com/divyarvit)

---

## 📄 License

This project is licensed under the MIT License — see [LICENSE](LICENSE) for details.

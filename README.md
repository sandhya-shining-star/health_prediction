# 🏥 MIRA — Medical Intelligence Robotic Automation

An AI-powered health prediction web application that analyses patient blood test results and generates intelligent health risk assessments using the Groq AI API.

Built as Task 1 submission for the **Junior AI/ML Developer** position at Gokul Infocare.

---

## 🎯 Project Overview

MIRA allows healthcare staff to manage patient records and receive AI-generated health predictions based on three key blood test values — Glucose, Haemoglobin, and Cholesterol. The AI categorises each patient as **Normal**, **Moderate Risk**, or **High Risk** with a detailed medical description.

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core backend language |
| Streamlit | Web application framework |
| SQLite | Persistent local database |
| Groq API (LLaMA 3.3 70B) | AI health prediction engine |
| python-dotenv | Secure API key management |

---

## ✨ Features

- ✅ Full CRUD — Create, Read, Update, Delete patient records
- ✅ AI-generated health risk prediction (Normal / Moderate Risk / High Risk)
- ✅ Real-time re-prediction when patient values are updated
- ✅ Input validation (email format, future date check, numeric values)
- ✅ Persistent storage using SQLite database
- ✅ Clean and simple UI built entirely in Python
- ✅ Secure API key handling with .env and .gitignore

---

## 📋 Patient Data Fields

| Field | Description |
|---|---|
| Full Name | Patient's full name |
| Date of Birth | Cannot be a future date |
| Email Address | Must be valid email format |
| Glucose (mg/dL) | Blood glucose level |
| Haemoglobin (g/dL) | Haemoglobin level |
| Cholesterol (mg/dL) | Cholesterol level |
| Remarks | AI-generated health prediction |

---

## 🚀 How to Run Locally

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/health-prediction-app.git
cd health-prediction-app
```

### 2. Create a virtual environment
```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up your API key
Create a `.env` file in the root folder and add:

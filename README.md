# 🛡️ Phishing Email Detector using Machine Learning

A Machine Learning project that detects phishing emails using a trained model and a simple web interface built with Flask.

---

## 🚀 Project Overview

This application helps detect whether an email is **phishing** or **legitimate** based on its textual content. It's designed to support cybersecurity awareness by identifying risky emails before users fall for scams.

---

## 🔍 Features

- ✅ Trained model using real phishing email dataset
- ✅ Text vectorization with TF-IDF
- ✅ Logistic Regression classifier
- ✅ Simple and clean HTML form for input
- ✅ Flask-based web interface

---

## 📁 Folder Structure

phishing-detector/
├── app.py # Flask app
├── phishing_detector.py # Core prediction logic
├── requirements.txt # Python dependencies
├── README.md # This file
├── .gitignore # Ignored files
├── data/
│ └── phishing_emails.csv
├── model/
│ ├── phishing_model.pkl
│ └── tfidf_vectorizer.pkl
├── templates/
│ └── index.html
└── static/
└── style.css (optional)

---

## ⚙️ Installation

1. **Clone the repository:**
git clone https://github.com/itz-krithick-raj/phishing-detector.git
cd phishing-detector

2. Install dependencies:
Run the application:
pip install -r requirements.txt

3. Run the application:
python app.py

Then open http://127.0.0.1:5000 in your browser.

Credits
Developed by Krithick Raj
Inspired by real-world cybersecurity threats
Built with 💻 Python, Flask, and Scikit-learn

License
This project is open-source and free to use under the MIT License.

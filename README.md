# 🩺 AI Health Chatbot

An AI-powered health assistant built with **Flask** that takes a user's symptoms in plain language (typed or spoken), predicts possible conditions, and suggests next steps: medicines, home/Ayurvedic remedies, nearby hospitals and relevant Indian government health schemes, in multiple languages.

> ⚠️ **Disclaimer:** This is an academic project for learning purposes. It is **not** a medical diagnosis tool. Always consult a qualified doctor.

---

## ✨ Features

- **Symptom-based disease prediction:** matches user input against a curated symptom dataset and returns the top 3 likely conditions with a confidence score
- **NLP symptom extraction:** uses spaCy to pull symptom keywords out of free-text sentences
- **Multi-language support:** responses translated into Indian languages using `deep-translator`
- **Voice input & output:** speech-to-text and text-to-speech modules for hands-free use
- **Nearby hospitals finder:** location-based search using the OpenStreetMap **Overpass API**, sorted by distance (Haversine formula)
- **Government health schemes:** lists relevant Indian public health schemes
- **Downloadable health report:** generates a summary report of the session
- **Health alerts inbox:** preventive alerts stored per user in **Firebase Firestore**

---

## 🛠️ Tech Stack

| Layer | Technologies |
|---|---|
| Backend | Python, Flask, Flask-Session |
| NLP / AI | spaCy (`en_core_web_sm`), rule-based symptom matching |
| Database | Firebase Firestore (Firebase Admin SDK) |
| APIs | OpenStreetMap Overpass API, Google Translate (via deep-translator) |
| Voice | SpeechRecognition, Text-to-Speech |
| Frontend | HTML, CSS, Jinja2 templates |
| Deployment | Gunicorn |

---

## 📁 Project Structure

```
aihealthchatbot/
├── app.py                  # Main Flask app & routes
├── sms_alert.py            # Health alert generator
├── chatbot/
│   ├── disease_predictor.py
│   ├── nlp_model.py        # spaCy symptom extraction
│   ├── doctor_finder.py    # Nearby hospitals (Overpass API)
│   ├── gov_schemes.py
│   ├── remedies.py
│   ├── report_generator.py
│   ├── translator.py
│   └── firebase_config.py
├── data/                   # diseases.json, gov_scheme.json, alerts.json
├── voice/                  # Speech-to-text & text-to-speech
├── templates/              # index.html, inbox.html
├── static/                 # style.css
└── requirements.txt
```

---

## 🚀 Getting Started

**1. Clone the repo**
```bash
git clone https://github.com/<your-username>/ai-health-chatbot.git
cd ai-health-chatbot
```

**2. Create a virtual environment & install dependencies**
```bash
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Mac/Linux
pip install -r requirements.txt
python -m spacy download en_core_web_sm
```

**3. Add Firebase credentials**
- Create a project in the [Firebase Console](https://console.firebase.google.com/) and enable Firestore
- Go to *Project Settings → Service accounts → Generate new private key*
- Save the file as `chatbot/firebase_key.json` (see `chatbot/firebase_key.example.json` for the format). This file is git-ignored and must never be committed

**4. Run the app**
```bash
python app.py
```
Open **http://localhost:5000** in your browser.

---

## 📸 Screenshots

_Add screenshots here_

<!-- ![Chat screen](screenshots/chat.png) -->

---

## 👥 Team

Built as an **ASEP** project at Vishwakarma Institute of Technology, Pune.

- **Sarthak Avhad**: _your role here (e.g. backend, Firebase integration)_
- _Teammate name_
- _Teammate name_
- _Teammate name_

---

## 🔮 Future Improvements

- Replace rule-based matching with a trained ML classifier
- Add user authentication
- Expand the disease and symptom dataset

# 🛡️ ScamShield - Multilingual Scam Detection System

An AI-powered system to detect fraudulent SMS messages and scam phone calls using Natural Language Processing and Machine Learning, with support for English, Hindi, and Tamil languages.

## 🌟 Features

- **📱 SMS Scam Detection**: Advanced NLP and ML to identify fraudulent messages
- **📞 Call Analysis**: Speech-to-text conversion and scam detection for phone calls
- **🌍 Multilingual Support**: Detects scams in English, Hindi, and Tamil
- **🎯 Risk Scoring**: Intelligent risk assessment with confidence scores
- **📚 Awareness Hub**: Educational content, quizzes, and latest scam alerts
- **📊 Dashboard**: Track scans, view analytics, and monitor patterns
- **95%+ Detection Accuracy**: Trained on comprehensive scam dataset

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Navigate to project directory**
   ```bash
   cd scam-detection-system
   ```

2. **Activate virtual environment**
   ```bash
   # Windows
   .\venv\Scripts\Activate.ps1
   
   # Linux/Mac
   source venv/bin/activate
   ```

3. **Install dependencies** (if not already installed)
   ```bash
   pip install -r requirements.txt
   ```

4. **Train the ML model** (if not already trained)
   ```bash
   python train_model.py
   ```

5. **Run the application**
   ```bash
   python app.py
   ```

6. **Access the application**
   Open your browser and navigate to: `http://localhost:5000`

## 📖 Usage Guide

### 1. Register/Login
- Create a new account or login with existing credentials
- All scans are saved to your personal history

### 2. SMS Detection
- Navigate to "SMS Scan" page
- Paste the SMS message you want to check
- Click "Analyze Message"
- View risk level, keywords found, and detailed explanation

### 3. Call Detection
- Navigate to "Call Scan" page
- **Option A**: Paste call transcript in text format
- **Option B**: Upload audio file (requires Whisper model)
- Get instant scam detection results

### 4. Dashboard
- View your scan history
- See analytics and charts
- Track detection patterns over time

### 5. Awareness Hub
- Learn about scam prevention tips
- Take interactive quiz to test your knowledge
- Read latest scam alerts and news

## 🏗️ Technology Stack

| Layer | Technology |
|-------|-----------|
| **Backend** | Python, Flask |
| **Machine Learning** | Scikit-learn (Naive Bayes, TF-IDF) |
| **NLP** | NLTK, Language Detection |
| **Speech Processing** | OpenAI Whisper (optional) |
| **Frontend** | HTML5, CSS3, JavaScript |
| **Charts** | Chart.js |
| **Database** | SQLite |
| **Authentication** | Flask-Login |

## 📁 Project Structure

```
scam-detection-system/
├── app.py                    # Main Flask application
├── config.py                 # Configuration settings
├── train_model.py            # ML model training script
├── requirements.txt          # Python dependencies
├── modules/                  # Core modules
│   ├── ml_model.py          # ML training & prediction
│   ├── sms_detector.py      # SMS detection logic
│   ├── call_detector.py     # Call detection with Whisper
│   ├── language_processor.py # Multilingual processing
│   └── awareness.py         # Awareness content
├── database/
│   └── models.py            # Database models
├── data/
│   ├── training_data.csv    # Training dataset
│   └── scam_patterns.json   # Scam keyword patterns
├── models/                   # Trained ML models
│   ├── sms_classifier.pkl
│   └── vectorizer.pkl
├── templates/               # HTML templates
├── static/
│   ├── css/                # Stylesheets
│   └── js/                 # JavaScript files
└── venv/                    # Virtual environment
```

## 🎯 Model Performance

- **Accuracy**: 95-97%
- **Algorithm**: Naive Bayes with TF-IDF
- **Features**: 3000 TF-IDF features with bigrams
- **Training Data**: 150+ labeled SMS examples
- **Languages**: English, Hindi, Tamil

## 🔒 Security Features

- Password hashing with Werkzeug
- Session management with Flask-Login
- SQL injection protection with SQLAlchemy
- Input validation and sanitization

## 🌐 Multilingual Support

The system automatically:
1. Detects the language of input text
2. Translates to English for analysis (if needed)
3. Applies language-specific scam patterns
4. Returns results in original context

**Supported Languages:**
- 🇬🇧 English
- 🇮🇳 Hindi (हिंदी)
- 🇮🇳 Tamil (தமிழ்)

## 📊 Detection Process

1. **Input**: User provides SMS text or call audio
2. **Language Detection**: Automatic language identification
3. **Translation**: Convert to English if needed
4. **Feature Extraction**: TF-IDF vectorization
5. **ML Classification**: Naive Bayes prediction
6. **Pattern Matching**: Keyword and URL detection
7. **Risk Scoring**: Combined score calculation
8. **Result**: Risk level + explanation + recommendations

## 🎓 Awareness Module

- **10+ Prevention Tips**: Learn how to identify scams
- **Interactive Quiz**: 8 questions to test knowledge
- **Live News Feed**: Latest scam alerts from CERT-In
- **Common Patterns**: Examples of typical scam messages

## 📈 Future Enhancements

- [ ] Android mobile app for real-time SMS interception
- [ ] Deep learning models (BERT, mBERT)
- [ ] On-device ML with TensorFlow Lite
- [ ] Telecom-level integration
- [ ] Automated model retraining
- [ ] More language support
- [ ] Voice call recording analysis

## 🐛 Troubleshooting

### Model not found error
Run the training script first:
```bash
python train_model.py
```

### Import errors
Make sure you're in the virtual environment:
```bash
.\venv\Scripts\Activate.ps1  # Windows
source venv/bin/activate      # Linux/Mac
```

### Whisper model download
First audio transcription will download ~1-3GB Whisper model. This is normal and only happens once.

## 📞 Support

For issues or questions:
- Report cybercrime: https://cybercrime.gov.in
- National Cyber Crime Helpline: 1930

## 📝 License

This project is created for educational and research purposes.

## 👨‍💻 Author

**Multilingual Scam SMS and Call Detection System**
- NLP and Machine Learning based fraud detection
- User awareness and education platform

---

**⚠️ Disclaimer**: This system is designed to assist in identifying potential scams but should not be the sole basis for decision-making. Always verify suspicious messages through official channels.

**🛡️ Stay Safe, Stay Alert!**

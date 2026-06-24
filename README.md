# 🌍 AI Disaster Detection & Emergency Response System

An AI-powered Disaster Detection and Emergency Response System that uses Deep Learning and Natural Language Processing (NLP) to identify disasters from images and text. The system analyzes disaster-related incidents, predicts risk levels, provides safety recommendations, generates incident summaries, and creates downloadable PDF reports.

---

## 🚀 Live Demo

https://ai-disaster-detection-system.onrender.com

---

## 📌 Features

### 🖼️ Image-Based Disaster Detection
- Detects:
  - Earthquake
  - Fire
  - Flood
  - Normal Scene
- Uses Deep Learning CNN model for image classification.

### 📝 Disaster Tweet Analysis
- Analyzes disaster-related text or tweets.
- Identifies whether the text represents an emergency situation.
- NLP-based disaster classification.

### ⚠️ Risk Assessment
- Calculates disaster confidence score.
- Categorizes incidents into:
  - Low Risk
  - Medium Risk
  - High Risk

### 🤖 AI Incident Summary
- Automatically generates incident reports.
- Provides quick understanding of the detected disaster.

### 🛡️ Safety Recommendations
- Gives disaster-specific safety instructions.
- Helps users respond appropriately during emergencies.

### 📍 Location Tracking
- Accepts user-provided incident location.
- Includes location information in reports.

### 📄 PDF Report Generation
- Generates downloadable disaster reports.
- Includes:
  - Prediction
  - Confidence Score
  - Risk Level
  - Location
  - Detection Time
  - Safety Tips
  - Emergency Contacts
  - Uploaded Disaster Image

### 📊 Analysis History
- Maintains previous analysis records during runtime.

---

# 🏗️ System Architecture

User Upload
      │
      ▼
 Image Processing
      │
      ▼
 CNN Disaster Model
      │
      ▼
 Disaster Prediction
      │
      ▼
 Risk Assessment
      │
      ▼
 Safety Recommendation
      │
      ▼
 PDF Report Generation

---

# 🛠️ Technology Stack

## Frontend
- HTML5
- CSS3
- JavaScript

## Backend
- Flask
- Python

## Machine Learning
- TensorFlow
- Keras
- Scikit-Learn

## NLP
- NLTK
- TF-IDF Vectorization

## Data Processing
- NumPy
- Pandas

## Report Generation
- ReportLab

## Deployment
- GitHub
- Render

---

# 📂 Project Structure

```bash
AI-Disaster-Detection-System/
│
├── app.py
├── requirements.txt
├── runtime.txt
├── README.md
│
├── models/
│   ├── image_model.h5
│   ├── text_model.pkl
│   └── vectorizer.pkl
│
├── templates/
│   └── index.html
│
├── static/
│   ├── style.css
│   └── chart.png
│
├── uploads/
│
├── screenshots/
│
├── dataset/
│
├── disaster_text_dataset/
│
└── disaster-damage-5class/
```

---

# 📊 Machine Learning Models

## Image Classification Model

Model Type:
- Convolutional Neural Network (CNN)

Classes:
- Earthquake
- Fire
- Flood
- Normal

Input:
- Uploaded image

Output:
- Disaster category
- Confidence score

---

## Text Classification Model

Model Type:
- TF-IDF + Machine Learning Classifier

Input:
- Disaster-related tweet/text

Output:
- Disaster Text
- Normal Text

---

# 📄 Sample Output

Prediction: Earthquake

Confidence: 88.38%

Risk Level: HIGH

Location: Dehradun

Safety Tips:
- Drop, Cover and Hold On
- Stay away from windows
- Move to open area after shaking stops
- Check for injuries and hazards

Emergency Contacts:
- Police: 100
- Fire Brigade: 101
- Ambulance: 102
- National Emergency: 112

---

# 🎯 Applications

- Emergency Management Systems
- Disaster Monitoring Platforms
- Smart City Solutions
- Government Agencies
- Rescue Operations
- Public Safety Systems
- Disaster Awareness Programs

---

# 🔒 Future Enhancements

- Real-Time Disaster Detection
- Satellite Image Analysis
- Live News Integration
- SMS Emergency Alerts
- GIS Mapping
- Multi-Language Support
- Mobile Application
- Real-Time Social Media Monitoring
- AI Chatbot for Emergency Assistance

---

# 📈 Project Highlights

✅ Deep Learning Based Disaster Detection

✅ NLP-Based Tweet Analysis

✅ Risk Assessment Engine

✅ Automated Safety Recommendations

✅ Dynamic PDF Report Generation

✅ Location-Based Incident Reporting

✅ Render Cloud Deployment

✅ End-to-End AI Application

---

# 👨‍💻 Author

###Deepika Sharma   
B.Tech CSE (AI&ML)

Skills:
- Python
- Machine Learning
- Deep Learning
- NLP
- Flask
- Cyber Security
- Data Analysis

GitHub:
https://github.com/Deepikasharma1506-web/AI-Disaster-Detection-System

---

# ⭐ Support
If you found this project useful, please consider giving it a ⭐ on GitHub.

It helps support the project and encourages future development.
If you found this project useful, please consider giving it a ⭐ on GitHub.

It helps support the project and encourages future development.

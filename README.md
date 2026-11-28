# 🎯 AI Career Prediction System

## 🚀 Project Overview

The **AI Career Prediction System** is a smart web application that predicts the most suitable career path for users based on their **skills, interests, and academic performance**.

This project uses **Machine Learning classification algorithms** to analyze user input and provide accurate career recommendations.

It is designed as a **real-world AI assistant** to help students and beginners make better career decisions.

---

## 💡 Problem Statement

Many students are confused about:

* Which career is right for them
* How their skills match industry roles
* What path to follow after studies

This system solves that by providing **data-driven career suggestions**.

---

## 🧠 Solution

The system:

1. Collects user input (skills, interests, marks, etc.)
2. Converts input into structured data
3. Uses a trained ML model to predict career options
4. Displays the best matching career with confidence score

---

## ✨ Key Features

* 🔍 Smart career prediction using ML
* 🧾 Skill & interest-based analysis
* 📊 Confidence score for each prediction
* 🌐 Simple and clean UI
* ⚡ Fast prediction response
* 🔄 Easily extendable with new careers

---

## 🛠️ Tech Stack

### 🔹 Frontend

* HTML, CSS, JavaScript
* Bootstrap (for UI design)

### 🔹 Backend

* Python (FastAPI & Uvicorn)
* SQLite (SQLAlchemy)

### 🔹 Machine Learning

* Scikit-learn
* Pandas
* Joblib

### 🔹 Model Used

* Random Forest Classifier (Scikit-learn Pipeline)

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/Meet292005/Career-Prediction-AI-ML-.git
cd Career-Prediction-AI-ML-
```

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate        # Windows
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Train Model (Optional)

```bash
python model.py
```

### 5️⃣ Run Application

```bash
python main.py
```

Or using Uvicorn directly:

```bash
uvicorn main:app --reload
```

Then open `http://127.0.0.1:8000` in your browser.

---

## 🧪 How It Works (Workflow)

1. User opens the web app
2. Enters:

   * Skills
   * Interests
   * Academic details
3. Backend processes input
4. ML model predicts best career
5. Result displayed with confidence

---

## 📊 Example

### Input:

* Skills: Python, Data Analysis, Problem Solving
* Interest: AI, Technology

### Output:

* 🎯 Career: Data Scientist
* 📈 Confidence: 85%

---

## 📈 Model Training

* Dataset contains multiple career categories
* Data preprocessing includes:

  * Encoding categorical values
  * Feature selection
* Model trained using classification algorithm
* Accuracy evaluated before deployment

---

## 🔮 Future Enhancements

* 🎤 Voice-based career assistant (AI Agent)
* 📱 Mobile App (React Native)
* 🌍 Multilingual support (for BharatGPT vision)
* 📊 Career roadmap generator
* 🔗 Job & internship recommendations

---

## 🧩 USP (Unique Selling Point)

* Combines **AI + Web App + Career Guidance**
* Beginner-friendly yet scalable
* Can be integrated into:

  * Colleges
  * Government platforms
  * Career counseling systems

---

## 🤝 Contributing

Feel free to fork this project and improve it.

---

## 📜 License

MIT License

---

## 👨‍💻 Author

**Meet Rathod**

---

## ⭐ Show Your Support

If you like this project, give it a ⭐ on GitHub!


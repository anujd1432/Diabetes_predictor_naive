<div align="center">

<!-- Banner -->
<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=6,11,20&height=200&section=header&text=🩺%20Diabetes%20Risk%20Predictor&fontSize=40&fontColor=fff&animation=twinkling&fontAlignY=35&desc=AI-Powered%20Early%20Detection%20System&descAlignY=55&descSize=18" width="100%"/>

<!-- Badges -->
<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white"/>
  <img src="https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white"/>
  <img src="https://img.shields.io/badge/ML-Gaussian%20NB-9B59B6?style=for-the-badge&logo=buffer&logoColor=white"/>
  <img src="https://img.shields.io/badge/Dataset-PIMA%20Indians-27AE60?style=for-the-badge&logo=kaggle&logoColor=white"/>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Status-Active-brightgreen?style=flat-square"/>
  <img src="https://img.shields.io/badge/License-MIT-blue?style=flat-square"/>
  <img src="https://img.shields.io/badge/PRs-Welcome-orange?style=flat-square"/>
  <img src="https://img.shields.io/badge/Made%20with-❤️-red?style=flat-square"/>
</p>

<br/>

> ### 🔮 *"Predict. Prevent. Protect."*
> An intelligent, beautifully designed web application that uses **Gaussian Naïve Bayes** Machine Learning to predict diabetes risk from 8 clinical health metrics — in real time.

<br/>

</div>

---
https://diabetespredictornaive-fylvm7ptawyhjyqigafqbh.streamlit.app/

---
## ✨ Features at a Glance

| 🎯 Feature | 📋 Description |
|-----------|---------------|
| 🤖 **ML-Powered** | Gaussian Naïve Bayes model trained on PIMA Indians Diabetes Dataset |
| ⚡ **Real-Time Prediction** | Instant risk assessment from 8 health inputs |
| 📊 **Confidence Scores** | Visual probability bars for both outcomes |
| 🎨 **Neon Dark UI** | Futuristic glassmorphism design with gradient animations |
| 📋 **Input Summary** | Color-coded recap of all entered patient metrics |
| 📱 **Responsive Layout** | Wide-layout, two-column design optimized for all screens |

---

## 🖼️ App Preview

<div align="center">

```
┌─────────────────────────────────────────────────────┐
│         🩺  DIABETES RISK PREDICTOR                  │
│   Powered by Gaussian Naïve Bayes · PIMA Dataset    │
├────────────────────┬────────────────────────────────┤
│  🔬 Health Metrics │  📊 Prediction Result          │
│                    │                                │
│  🤰 Pregnancies    │  ✅ LOW RISK  /  ⚠️ HIGH RISK  │
│  🍬 Glucose        │                                │
│  💓 Blood Pressure │  📈 Confidence Scores          │
│  📏 Skin Thickness │  ████████░░  No Diabetes 78%  │
│  💉 Insulin        │  ███░░░░░░░  Diabetes   22%   │
│  ⚖️  BMI           │                                │
│  🧬 Pedigree Func  │  📋 Input Summary              │
│  🎂 Age            │  [Colorful metric cards]       │
│                    │                                │
│  [⚡ PREDICT RISK] │                                │
└────────────────────┴────────────────────────────────┘
```

</div>

---

## 🧠 How It Works

```mermaid
graph LR
    A[👤 User Input\n8 Health Metrics] --> B[🔄 Feature Array\nnp.array]
    B --> C[🤖 Gaussian NB Model\n.pkl file]
    C --> D{🎯 Prediction}
    D -->|Class 0| E[✅ Low Risk\nNo Diabetes]
    D -->|Class 1| F[⚠️ High Risk\nDiabetes Detected]
    C --> G[📊 Probability Scores\npredict_proba]
    G --> H[📈 Confidence Bars\nVisual Display]
```

---

## 📊 Input Features

```python
features = [
    "Pregnancies",        # 🤰 Number of pregnancies
    "Glucose",            # 🍬 Plasma glucose concentration (mg/dL)
    "BloodPressure",      # 💓 Diastolic blood pressure (mm Hg)
    "SkinThickness",      # 📏 Triceps skin fold thickness (mm)
    "Insulin",            # 💉 2-Hour serum insulin (mu U/ml)
    "BMI",                # ⚖️  Body Mass Index (kg/m²)
    "DiabetesPedigreeFunction",  # 🧬 Genetic risk score
    "Age"                 # 🎂 Age in years
]
```

---

## 🚀 Getting Started

### 📋 Prerequisites

- Python 3.8+
- pip package manager

### ⚙️ Installation

```bash
# 1️⃣ Clone the repository
git clone https://github.com/yourusername/diabetes-risk-predictor.git
cd diabetes-risk-predictor

# 2️⃣ Install dependencies
pip install -r requirements.txt

# 3️⃣ Ensure model file is in place
# Place diabites.pkl in the project root

# 4️⃣ Run the app 🎉
streamlit run new.py
```

### 📦 Requirements

```txt
streamlit
joblib
pandas
numpy
scikit-learn
```

---

## 🗂️ Project Structure

```
📁 diabetes-risk-predictor/
│
├── 🐍 new.py                  # Main Streamlit application
├── 🤖 diabites.pkl            # Pre-trained Gaussian NB model
├── 📄 requirements.txt        # Python dependencies
└── 📖 README.md               # You are here!
```

---

## 🔬 Model Details

<div align="center">

| 🏷️ Parameter | 📌 Value |
|-------------|---------|
| **Algorithm** | Gaussian Naïve Bayes |
| **Dataset** | PIMA Indians Diabetes Database |
| **Input Features** | 8 Clinical Variables |
| **Output Classes** | 2 (Diabetic / Non-Diabetic) |
| **Framework** | scikit-learn |
| **Serialization** | joblib (.pkl) |

</div>

---

## 🎨 Tech Stack

<div align="center">

<img src="https://skillicons.dev/icons?i=python,git,github&theme=dark" />

| Layer | Technology |
|-------|-----------|
| 🎨 **Frontend** | Streamlit + Custom CSS (Glassmorphism) |
| 🤖 **ML Model** | scikit-learn — Gaussian Naïve Bayes |
| 💾 **Model Storage** | joblib (.pkl serialization) |
| 🔢 **Data Processing** | NumPy |
| 🖋️ **Fonts** | Google Fonts — Orbitron + Nunito |

</div>

---

## ⚠️ Disclaimer

> 🏥 This application is built **for educational and learning purposes only**.  
> It is **not** a substitute for professional medical advice, diagnosis, or treatment.  
> Always consult a **qualified healthcare professional** for any medical concerns.

---

## 🤝 Contributing

Contributions are always welcome! 🎉

1. 🍴 Fork the repository
2. 🌿 Create your feature branch: `git checkout -b feature/AmazingFeature`
3. 💾 Commit your changes: `git commit -m 'Add some AmazingFeature'`
4. 📤 Push to the branch: `git push origin feature/AmazingFeature`
5. 🔄 Open a Pull Request

---

## 📬 Connect With Me

<div align="center">

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/anuj-dubey-9804a3358)
[![GitHub](https://img.shields.io/badge/GitHub-100000?style=for-the-badge&logo=github&logoColor=white)](https://github.com/anujd1432)


</div>

---

## 📄 License

Distributed under the **MIT License**. See `LICENSE` for more information.

---

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=6,11,20&height=100&section=footer"/>

**⭐ If you found this useful, please give it a star! It means a lot. ⭐**

*Made with 💜 and lots of ☕*

</div>

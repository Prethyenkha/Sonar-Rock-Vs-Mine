# 🎯 Sonar Rock vs Mine Prediction

This project is a **machine learning web application** built using **Flask** and a **Logistic Regression model**.  
It predicts whether a sonar signal is bouncing off a **Rock** or a **Mine** based on 60 sonar feature values.

---

## 🚀 Features

- Logistic Regression model trained on sonar dataset
- Web interface for entering 60 feature values
- Prediction displayed with **color-coded result**:
  - 🟩 Rock → Green
  - 🟥 Mine → Red
- Deployed using Flask with HTML, CSS

---

## 🛠️ Project Structure

sonar-flask-app/
│── app.py # Flask backend
│── sonar_model.pkl # Trained model (saved with joblib)
│── requirements.txt # Dependencies
│
├── templates/
│ └── index.html # HTML frontend
│
└── static/
└── style.css # Styling


---

## ⚙️ Installation & Setup

1. Clone or download this project.
2. Install dependencies:
 
   ```bash
   pip install -r requirements.txt
Place your trained model as sonar_model.pkl in the root folder.

Run the Flask app:

bash
python app.py
Open browser → http://127.0.0.1:5000/

📂 Training the Model
If you want to train your own model:

python
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
import joblib

data = pd.read_csv('sonar_data.csv')
X = data.iloc[:, :-1]
y = data.iloc[:, -1]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

joblib.dump(model, 'sonar_model.pkl')

## 🖼️ App Preview️

<img width="1365" height="617" alt="Screenshot 2025-08-05 145353" src="https://github.com/user-attachments/assets/1fcd97a4-84f5-4bd4-92c0-564c540659ae" />


---

# 🚢 Titanic Survival Prediction

A web app that estimates whether a Titanic passenger would have survived, using Logistic Regression.

## Technologies
- Frontend: HTML, CSS, JavaScript
- Backend: Python, Flask
- Machine Learning: Pandas, Scikit-learn, Joblib

## Project structure

    ├── README.md
    ├── requirements.txt
    ├── start.bat
    ├── backend/   app.py, train_model.py, titanic.csv, notebook
    └── frontend/  index.html, style.css, script.js

## Run

    pip install -r requirements.txt
    cd backend
    python train_model.py
    python app.py

Open http://127.0.0.1:5001 (on Windows you can double-click start.bat after installing the requirements).

To run the notebook, also install: notebook numpy matplotlib seaborn

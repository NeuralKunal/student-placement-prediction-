
from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd
from pathlib import Path

app = FastAPI(title="Student Placement Predictor")

# Load saved model and feature columns
BASE_DIR = Path(__file__).resolve().parent.parent

model = joblib.load(BASE_DIR / "models" / "placement_model.pkl")
model_columns = joblib.load(BASE_DIR / "models" / "model_columns.pkl")


# Student input features
class StudentInput(BaseModel):
    Age: int
    Gender: str
    State: str
    Branch: str
    College_Tier: str
    CGPA: float
    Attendance_Percentage: float
    DSA_Problems_Solved: int
    Aptitude_Score: int
    Communication_Score: int
    Projects_Count: int
    Internships_Count: int
    Certifications_Count: int
    Open_Source_Contributions: float
    GitHub_Contributions: int
    LinkedIn_Activity_Score: float
    Hackathons_Participated: int
    Competitive_Programming_Rating: int
    Study_Hours_Per_Week: int
    Soft_Skills_Score: int
    Leadership_Experience: str
    Extracurricular_Activities: int


# Prediction endpoint
@app.post("/predict")
def predict_placement(student: StudentInput):

    data = pd.DataFrame([student.model_dump()])

    data = pd.get_dummies(data, dtype=int)
    data = data.reindex(columns=model_columns, fill_value=0)

    prediction = model.predict(data)[0]

    return {"Placement_Status": prediction}


@app.get("/")
def home():
    return {"message": "Student Placement Predictor API is running"}

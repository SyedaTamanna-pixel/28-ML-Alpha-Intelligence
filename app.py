from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np
import os
from utils import get_student_insights

app = FastAPI()

# Load models safely
model = joblib.load("model.pkl")
scaler = joblib.load("scaler.pkl")
le = joblib.load("encoder.pkl")

class StudentInput(BaseModel):
    StudyHours: float
    Attendance: float
    AssignmentCompletion: float
    StressLevel: int
    Sem1_Marks: float
    Sem2_Marks: float
    Sem3_Marks: float
    Sem4_Marks: float

@app.get("/")
def read_root():
    return {"status": "Online"}

@app.post("/predict")
def predict_performance(s: StudentInput):
    features = np.array([[s.StudyHours, s.Attendance, s.AssignmentCompletion, 
                          s.StressLevel, s.Sem1_Marks, s.Sem2_Marks, 
                          s.Sem3_Marks, s.Sem4_Marks]])
    
    scaled = scaler.transform(features)
    pred = model.predict(scaled)[0]
    label = le.inverse_transform([pred])[0]
    
    return get_student_insights(s.dict(), label)
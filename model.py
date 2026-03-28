import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler, LabelEncoder
import joblib
import os

# Create data directory if it doesn't exist
if not os.path.exists('data'):
    os.makedirs('data')

# LOAD DATA - Ensure this filename matches your folder exactly
df = pd.read_excel("data/student_performance_enhanced.xlsx")

# PREPROCESSING
le = LabelEncoder()
df['Pass_Fail'] = le.fit_transform(df['Pass_Fail']) # Pass=1, Fail=0

# Selecting the 8 features used in your app.py
features = ['StudyHours', 'Attendance', 'AssignmentCompletion', 'StressLevel', 
            'Sem1_Marks', 'Sem2_Marks', 'Sem3_Marks', 'Sem4_Marks']

X = df[features]
y = df['Pass_Fail']

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2, random_state=42)

# TRAIN
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# SAVE
joblib.dump(model, "model.pkl")
joblib.dump(scaler, "scaler.pkl")
joblib.dump(le, "encoder.pkl")

print(f"✅ Accuracy: {model.score(X_test, y_test):.2%}. Model files generated!")
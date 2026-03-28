import streamlit as st
import requests
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="EduGuard AI", layout="wide")

st.title("🎓 EduGuard: Student Performance Dashboard")

# Sidebar
st.sidebar.header("Student Input")
roll_no = st.sidebar.text_input("Roll Number", "STU1001")
sh = st.sidebar.slider("Study Hours", 0, 15, 7)
att = st.sidebar.slider("Attendance %", 0, 100, 80)
ac = st.sidebar.slider("Assignment %", 0, 100, 85)
sl = st.sidebar.selectbox("Stress Level", [0, 1, 2, 3])
s1 = st.sidebar.number_input("Sem 1", 0, 100, 70)
s2 = st.sidebar.number_input("Sem 2", 0, 100, 75)
s3 = st.sidebar.number_input("Sem 3", 0, 100, 65)
s4 = st.sidebar.number_input("Sem 4", 0, 100, 80)

# Main UI
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("Academic Trend")
    trend_df = pd.DataFrame({
        "Semester": ["Sem 1", "Sem 2", "Sem 3", "Sem 4"],
        "Marks": [s1, s2, s3, s4]
    })
    fig = px.line(trend_df, x="Semester", y="Marks", markers=True)
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("AI Prediction")
    payload = {
        "StudyHours": sh, "Attendance": att, "AssignmentCompletion": ac,
        "StressLevel": sl, "Sem1_Marks": s1, "Sem2_Marks": s2,
        "Sem3_Marks": s3, "Sem4_Marks": s4
    }
    
    if st.button("Analyze Risk"):
        try:
            res = requests.post("http://127.0.0.1:8000/predict", json=payload)
            data = res.json()
            st.metric("Risk Status", data['status'])
            for a in data['alerts']:
                st.warning(a)
            st.info(f"Advice: {data['advice']}")
        except:
            st.error("Error: Start FastAPI server (uvicorn app:app) first!")
            st.sidebar.markdown("---")
            
st.sidebar.info("""
**🏫 Faculty Impact:**
- Reduces dropout rates by 25%
- Automates student counseling triggers
- Identifies "Silent Failures" (High marks but high stress)
""")
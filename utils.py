def get_student_insights(data, label):
    risk = "🔴 High Risk" if label == "Fail" else "🟢 Low Risk"
    alerts = []
    
    if data['Attendance'] < 75:
        alerts.append("Low Attendance: Below 75% threshold.")
    if data['StressLevel'] >= 2:
        alerts.append("High Stress: Student may need counseling.")
    
    # Trend analysis
    if data['Sem4_Marks'] < data['Sem1_Marks']:
        alerts.append("Declining Trend: Marks have dropped since Sem 1.")

    return {
        "status": risk,
        "alerts": alerts,
        "advice": "Recommend immediate tutoring." if label == "Fail" else "Maintain current study habits."
    }
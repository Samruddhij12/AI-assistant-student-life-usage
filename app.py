import streamlit as st
import joblib
import pandas as pd

# Load trained model
model = joblib.load("model.pkl")

st.title("AI Assistant Student Usage Predictor")

# Inputs from user
student_level = st.selectbox("Student Level", ["High School", "Undergraduate", "Graduate"])
discipline = st.selectbox("Discipline", ['Computer Science', 'Psychology', 'Business', 'Biology', 'Math', 'History', 'Engineering'])
session_length = st.number_input("Session Length (minutes)", min_value=1, max_value=120)
total_prompts = st.number_input("Total Prompts", min_value=1, max_value=50)
task_type = st.selectbox("Task Type", ['Studying', 'Coding', 'Writing', 'Brainstorming', 'Homework Help', 'Research'])
ai_assistance = st.slider("AI Assistance Level", 1, 5)  
final_outcome = st.selectbox("Final Outcome", ['Assignment Completed', 'Idea Drafted', 'Confused', 'Gave Up'])
satisfactory_rating = st.slider("Satisfaction Rating", 1, 5)

# Create dataframe
input_data = pd.DataFrame([{
    "StudentLevel": student_level,
    "Discipline": discipline,
    "SessionLengthMin": session_length,
    "TotalPrompts": total_prompts,
    "TaskType": task_type,
    "AI_AssistanceLevel": ai_assistance,
    "FinalOutcome": final_outcome,
    "UsedAgain": False,
    "SatisfactionRating": satisfactory_rating
}])

# Predict
if st.button("Predict Outcome"):
    prediction = model.predict(input_data)[0]
    st.success(f"Used Again: {prediction}")

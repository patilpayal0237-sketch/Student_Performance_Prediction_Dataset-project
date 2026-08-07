import streamlit as st

st.title("Student_Performance_Prediction Project")

import pickle as pkl

model = pkl.load(open("model.pkl","rb+"))
scaler = pkl.load(open("scaler.pkl","rb+"))

student_id = st.number_input("Enter Student ID", min_value=1)

Gender = st.selectbox("Enter Gender", ["Male","Female","Other"])

if Gender == "Male":
    Gender = 0
elif Gender == "Female":
    Gender = 1
else:
    Gender = 2

age = st.number_input("Enter Age", min_value=5, max_value=100)
study_hours = st.number_input("Enter Study Hours", min_value=0.0)
attendance = st.number_input("Enter Attendance (%)", min_value=0.0, max_value=100.0)
assignments = st.number_input("Enter Assignment Marks", min_value=0.0)
midterm_marks = st.number_input("Enter Midterm Marks", min_value=0.0)
final_marks = st.number_input("Enter Final Marks", min_value=0.0)

internet_access = st.selectbox("Internet Access", ["Yes","No"])

if internet_access == "Yes":
    internet_access = 1
else:
    internet_access = 0

extra_classes = st.selectbox("Extra Classes", ["Yes","No"])

if extra_classes == "Yes":
    extra_classes = 1
else:
    extra_classes = 0                                                                                         

if st.button("Check"):

    result = model.predict(
        scaler.transform([[student_id, Gender, age, study_hours, attendance, assignments, midterm_marks, final_marks, internet_access, extra_classes]])
    )

    result = result[0]

    if result == 0:
        st.error("Student is Fail")
    else:
        st.success("Student is Pass")


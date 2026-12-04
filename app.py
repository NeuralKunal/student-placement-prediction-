
import streamlit as st
import requests

st.set_page_config(
    page_title="Student Placement Predictor",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 Student Placement Predictor")
st.write("Predict student placement readiness using Machine Learning.")

with st.form("student_form"):

    st.header("Student Details")

    age = st.number_input("Age", 16, 40, 22)
    gender = st.selectbox("Gender", ["Male", "Female", "Other"])
    state = st.text_input("State", "Madhya Pradesh")

    branch = st.selectbox(
        "Branch",
        ["CSE", "AIML", "IT", "ECE", "EEE",
         "Mechanical", "Civil", "Chemical"]
    )

    college_tier = st.selectbox(
        "College Tier", ["Tier-1", "Tier-2", "Tier-3"]
    )

    cgpa = st.number_input("CGPA", 0.0, 10.0, 8.0)
    attendance = st.number_input(
        "Attendance Percentage", 0.0, 100.0, 85.0
    )

    st.header("Skills & Activities")

    dsa = st.number_input("DSA Problems Solved", 0, value=100)
    aptitude = st.number_input("Aptitude Score", 0, 100, 70)
    communication = st.number_input(
        "Communication Score", 0, 100, 70
    )

    projects = st.number_input("Projects Count", 0, value=2)
    internships = st.number_input("Internships Count", 0, value=1)
    certifications = st.number_input(
        "Certifications Count", 0, value=2
    )

    open_source = st.number_input(
        "Open Source Contributions", 0.0, value=5.0
    )
    github = st.number_input("GitHub Contributions", 0, value=50)
    linkedin = st.number_input(
        "LinkedIn Activity Score", 0.0, 100.0, 50.0
    )

    hackathons = st.number_input(
        "Hackathons Participated", 0, value=1
    )
    cp_rating = st.number_input(
        "Competitive Programming Rating", 0, value=1000
    )
    study_hours = st.number_input(
        "Study Hours Per Week", 0, value=20
    )
    soft_skills = st.number_input(
        "Soft Skills Score", 0, 100, 70
    )

    leadership = st.selectbox(
        "Leadership Experience", ["Yes", "No"]
    )
    extracurricular = st.number_input(
        "Extracurricular Activities", 0, value=2
    )

    submitted = st.form_submit_button("Predict Placement")


if submitted:

    student_data = {
        "Age": age,
        "Gender": gender,
        "State": state,
        "Branch": branch,
        "College_Tier": college_tier,
        "CGPA": cgpa,
        "Attendance_Percentage": attendance,
        "DSA_Problems_Solved": dsa,
        "Aptitude_Score": aptitude,
        "Communication_Score": communication,
        "Projects_Count": projects,
        "Internships_Count": internships,
        "Certifications_Count": certifications,
        "Open_Source_Contributions": open_source,
        "GitHub_Contributions": github,
        "LinkedIn_Activity_Score": linkedin,
        "Hackathons_Participated": hackathons,
        "Competitive_Programming_Rating": cp_rating,
        "Study_Hours_Per_Week": study_hours,
        "Soft_Skills_Score": soft_skills,
        "Leadership_Experience": leadership,
        "Extracurricular_Activities": extracurricular
    }

    try:
        response = requests.post(
            "http://127.0.0.1:8000/predict",
            json=student_data
        )

        if response.status_code == 200:

            result = response.json()["Placement_Status"]

            st.subheader("Prediction Result")

            if result == "Placed":

                st.markdown(
                    """
                    <div style="
                        background: linear-gradient(135deg, #11998e, #38ef7d);
                        padding: 30px;
                        border-radius: 20px;
                        text-align: center;
                        color: white;
                        box-shadow: 0 5px 15px #0002;
                    ">
                        <h2 style="font-size: 32px; margin: 0;">
                            🎉 PLACED
                        </h2>
                        <p style="font-size: 20px; margin-bottom: 0;">
                            Predicted Placement Status
                        </p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            else:

                st.markdown(
                    """
                    <div style="
                        background: linear-gradient(135deg, #ff512f, #dd2476);
                        padding: 30px;
                        border-radius: 20px;
                        text-align: center;
                        color: white;
                        box-shadow: 0 5px 15px #0002;
                    ">
                        <h2 style="font-size: 32px; margin: 0;">
                            📈 NOT PLACED
                        </h2>
                        <p style="font-size: 20px; margin-bottom: 0;">
                            Predicted Placement Status
                        </p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

        else:
            st.error(f"API Error: {response.text}")

    except requests.exceptions.ConnectionError:
        st.error("FastAPI server is not running. Start the API first.")

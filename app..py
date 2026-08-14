import json
from abc import ABC, abstractmethod
from pathlib import Path
from datetime import datetime

import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

# ----------------------------------------------------------------------
# Page config
# ----------------------------------------------------------------------
st.set_page_config(
    page_title="EduManage | Ultra Sky-Blue Edition",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ----------------------------------------------------------------------
# Custom CSS Styling - VIBRANT SKY BLUE & ROYAL SAPPHIRE THEME
# ----------------------------------------------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&display=swap');

    /* Global reset & typography */
    html, body, [class*="css"], .stApp {
        font-family: 'Plus Jakarta Sans', sans-serif;
    }

    /* VIBRANT SKY BLUE MAIN BACKGROUND */
    .stApp {
        background: linear-gradient(135deg, #075985 0%, #0284c7 35%, #0369a1 70%, #0f172a 100%);
        background-attachment: fixed;
        color: #ffffff;
    }

    /* Hide standard chrome */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    /* VIBRANT SKY BLUE SIDEBAR */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0c4a6e 0%, #0369a1 50%, #075985 100%) !important;
        border-right: 2px solid #38bdf8 !important;
        box-shadow: 4px 0 25px rgba(2, 132, 199, 0.4);
    }

    section[data-testid="stSidebar"] * {
        color: #f0f9ff !important;
    }

    .sidebar-brand {
        display: flex;
        align-items: center;
        gap: 12px;
        padding: 15px 10px;
        background: rgba(56, 189, 248, 0.15);
        border: 1px solid rgba(125, 211, 252, 0.4);
        border-radius: 16px;
        margin-bottom: 15px;
    }

    .sidebar-brand-icon {
        background: linear-gradient(135deg, #38bdf8, #0284c7);
        width: 48px;
        height: 48px;
        border-radius: 14px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 24px;
        box-shadow: 0 0 20px #38bdf8;
    }

    .sidebar-brand-text {
        font-size: 1.5rem;
        font-weight: 800;
        color: #ffffff !important;
        text-shadow: 0 2px 10px rgba(0, 0, 0, 0.3);
    }

    /* HERO BANNER - ELECTRIC SKY BLUE GLOW */
    .hero-container {
        background: linear-gradient(135deg, #0284c7 0%, #38bdf8 50%, #0369a1 100%);
        border: 2px solid #7dd3fc;
        border-radius: 26px;
        padding: 2.5rem 3rem;
        margin-bottom: 2rem;
        box-shadow: 0 20px 50px rgba(56, 189, 248, 0.45), inset 0 2px 4px rgba(255, 255, 255, 0.5);
        position: relative;
        overflow: hidden;
    }

    .hero-container::after {
        content: "";
        position: absolute;
        top: -40%;
        right: -5%;
        width: 320px;
        height: 320px;
        background: radial-gradient(circle, rgba(255, 255, 255, 0.4) 0%, rgba(0, 0, 0, 0) 70%);
        border-radius: 50%;
        pointer-events: none;
    }

    .hero-title {
        margin: 0;
        font-size: 2.6rem;
        font-weight: 800;
        letter-spacing: -0.02em;
        color: #ffffff;
        text-shadow: 0 3px 15px rgba(0, 50, 100, 0.4);
    }

    .hero-subtitle {
        margin-top: 0.6rem;
        font-size: 1.15rem;
        color: #f0f9ff;
        font-weight: 500;
        max-width: 700px;
    }

    .hero-badges {
        display: flex;
        gap: 12px;
        margin-top: 1.4rem;
        flex-wrap: wrap;
    }

    .hero-badge {
        background: rgba(255, 255, 255, 0.25);
        backdrop-filter: blur(8px);
        border: 1px solid #ffffff;
        padding: 0.4rem 1.1rem;
        border-radius: 99px;
        font-size: 0.85rem;
        font-weight: 700;
        color: #ffffff;
        box-shadow: 0 4px 15px rgba(0,0,0,0.15);
    }

    /* VIBRANT METRIC STAT CARDS - SKY BLUE GLASS */
    .stat-card-wrapper {
        background: linear-gradient(135deg, rgba(12, 74, 110, 0.85), rgba(2, 132, 199, 0.75));
        backdrop-filter: blur(16px);
        border: 2px solid #38bdf8;
        border-radius: 22px;
        padding: 1.5rem 1.8rem;
        box-shadow: 0 12px 35px rgba(2, 132, 199, 0.35);
        transition: all 0.35s cubic-bezier(0.4, 0, 0.2, 1);
        position: relative;
        overflow: hidden;
    }

    .stat-card-wrapper:hover {
        transform: translateY(-6px) scale(1.02);
        border-color: #7dd3fc;
        box-shadow: 0 20px 45px rgba(56, 189, 248, 0.6);
    }

    .stat-card-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
    }

    .stat-card-icon {
        width: 52px;
        height: 52px;
        border-radius: 16px;
        background: linear-gradient(135deg, #38bdf8, #0284c7);
        border: 1px solid #7dd3fc;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.6rem;
        box-shadow: 0 6px 18px rgba(56, 189, 248, 0.5);
    }

    .stat-card-val {
        font-size: 2.5rem;
        font-weight: 800;
        margin-top: 0.8rem;
        color: #e0f2fe;
        text-shadow: 0 0 20px rgba(56, 189, 248, 0.8);
    }

    .stat-card-label {
        font-size: 0.92rem;
        font-weight: 700;
        color: #bae6fd;
        margin-top: 0.2rem;
        text-transform: uppercase;
        letter-spacing: 0.06em;
    }

    /* SKY BLUE GLASS PANELS */
    .glass-panel {
        background: linear-gradient(135deg, rgba(12, 74, 110, 0.75) 0%, rgba(3, 105, 161, 0.8) 100%);
        backdrop-filter: blur(18px);
        border: 2px solid rgba(56, 189, 248, 0.4);
        border-radius: 22px;
        padding: 2rem 2.4rem;
        margin-bottom: 2rem;
        box-shadow: 0 15px 40px rgba(7, 89, 133, 0.4);
    }

    .panel-title {
        font-size: 1.4rem;
        font-weight: 800;
        color: #f0f9ff;
        margin-bottom: 1.3rem;
        display: flex;
        align-items: center;
        gap: 12px;
        border-bottom: 2px solid rgba(56, 189, 248, 0.3);
        padding-bottom: 10px;
    }

    /* SKY BLUE FORM CONTROLS */
    .stTextInput > div > div > input,
    .stNumberInput > div > div > input,
    .stSelectbox > div > div {
        background: rgba(8, 47, 73, 0.85) !important;
        border: 2px solid #38bdf8 !important;
        border-radius: 14px !important;
        color: #ffffff !important;
        font-weight: 600 !important;
        padding: 10px 14px !important;
    }

    .stTextInput > div > div > input:focus,
    .stNumberInput > div > div > input:focus {
        border-color: #7dd3fc !important;
        box-shadow: 0 0 0 4px rgba(56, 189, 248, 0.45) !important;
    }

    /* VIBRANT SKY BLUE BUTTONS */
    div.stButton > button {
        background: linear-gradient(135deg, #38bdf8 0%, #0284c7 100%) !important;
        color: #ffffff !important;
        border: 1px solid #7dd3fc !important;
        border-radius: 14px !important;
        padding: 0.7rem 1.8rem !important;
        font-weight: 800 !important;
        font-size: 1rem !important;
        letter-spacing: 0.03em !important;
        box-shadow: 0 6px 22px rgba(56, 189, 248, 0.5) !important;
        transition: all 0.3s ease !important;
        width: 100%;
    }

    div.stButton > button:hover {
        background: linear-gradient(135deg, #7dd3fc 0%, #38bdf8 100%) !important;
        color: #0369a1 !important;
        box-shadow: 0 10px 30px rgba(125, 211, 252, 0.7) !important;
        transform: translateY(-3px) !important;
    }

    /* CUSTOM BADGES & CHIPS */
    .role-badge-student {
        background: #0284c7;
        color: #ffffff;
        border: 1px solid #7dd3fc;
        padding: 0.3rem 0.8rem;
        border-radius: 10px;
        font-size: 0.78rem;
        font-weight: 800;
    }

    .role-badge-teacher {
        background: #0369a1;
        color: #e0f2fe;
        border: 1px solid #38bdf8;
        padding: 0.3rem 0.8rem;
        border-radius: 10px;
        font-size: 0.78rem;
        font-weight: 800;
    }

    .grade-chip {
        display: inline-flex;
        align-items: center;
        background: rgba(2, 132, 199, 0.6);
        border: 1px solid #38bdf8;
        border-radius: 12px;
        padding: 0.45rem 0.9rem;
        margin: 0.25rem;
        font-size: 0.88rem;
    }
    .grade-chip-subject { color: #e0f2fe; font-weight: 600; }
    .grade-chip-score { color: #ffffff; font-weight: 800; margin-left: 8px; text-shadow: 0 0 10px #38bdf8; }

    /* EXPANDER STYLING - SKY BLUE HEADER */
    .streamlit-expanderHeader {
        background: linear-gradient(90deg, rgba(3, 105, 161, 0.9), rgba(2, 132, 199, 0.8)) !important;
        border-radius: 16px !important;
        border: 2px solid #38bdf8 !important;
        color: #ffffff !important;
        font-weight: 700 !important;
        padding: 12px 18px !important;
    }

    /* DataFrame styling */
    .stDataFrame {
        border-radius: 16px;
        border: 2px solid #38bdf8;
        overflow: hidden;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ----------------------------------------------------------------------
# Data layer (JSON database persistence)
# ----------------------------------------------------------------------
DATABASE = "school_data.json"


def load_data():
    if Path(DATABASE).exists():
        with open(DATABASE, "r") as f:
            content = f.read()
            if content:
                try:
                    return json.loads(content)
                except Exception:
                    pass
    return {"students": [], "teachers": []}


def save_data(data):
    with open(DATABASE, "w") as f:
        json.dump(data, f, indent=4)


def seed_demo_data():
    demo_students = [
        {
            "name": "Aarav Sharma",
            "age": 16,
            "email": "aarav.sharma@school.edu",
            "roll_no": "STU-101",
            "grades": {"Mathematics": 92.5, "Physics": 88.0, "Computer Science": 96.0},
        },
        {
            "name": "Ananya Roy",
            "age": 17,
            "email": "ananya.roy@school.edu",
            "roll_no": "STU-102",
            "grades": {"Mathematics": 85.0, "Chemistry": 90.0, "English": 91.5},
        },
        {
            "name": "Rohan Verma",
            "age": 16,
            "email": "rohan.v@school.edu",
            "roll_no": "STU-103",
            "grades": {"Physics": 78.5, "Biology": 84.0, "Mathematics": 80.0},
        },
        {
            "name": "Diya Patel",
            "age": 15,
            "email": "diya.patel@school.edu",
            "roll_no": "STU-104",
            "grades": {"Computer Science": 99.0, "Mathematics": 94.0, "Physics": 91.0},
        },
    ]

    demo_teachers = [
        {
            "name": "Dr. Vikram Malhotra",
            "age": 42,
            "email": "v.malhotra@school.edu",
            "subject": "Mathematics",
            "emp_id": "TCH-001",
        },
        {
            "name": "Prof. Meera Kapoor",
            "age": 38,
            "email": "m.kapoor@school.edu",
            "subject": "Physics",
            "emp_id": "TCH-002",
        },
        {
            "name": "Mr. Rajesh Sengupta",
            "age": 35,
            "email": "r.sengupta@school.edu",
            "subject": "Computer Science",
            "emp_id": "TCH-003",
        },
    ]

    data = {"students": demo_students, "teachers": demo_teachers}
    save_data(data)
    st.session_state.data = data
    return data


if "data" not in st.session_state:
    st.session_state.data = load_data()

data = st.session_state.data


# ----------------------------------------------------------------------
# OOP Models
# ----------------------------------------------------------------------
class Persons(ABC):
    @abstractmethod
    def get_role(self):
        pass

    @staticmethod
    def validate_email(email: str) -> bool:
        return "@" in email and "." in email


class Student(Persons):
    def get_role(self):
        return "student"

    def register(self, name, age, email, roll_no):
        if not name or not email or not roll_no:
            return False, "Please fill in all required fields."
        if not Persons.validate_email(email):
            return False, "Please provide a valid email address (e.g. user@domain.com)."
        for s in data["students"]:
            if s["roll_no"].lower() == roll_no.lower():
                return False, f"A student with Roll Number '{roll_no}' already exists."
        data["students"].append(
            {
                "name": name,
                "age": age,
                "email": email,
                "roll_no": roll_no,
                "grades": {},
            }
        )
        save_data(data)
        return True, f"🎉 Student '{name}' registered successfully!"

    def add_grade(self, roll_no, subject, marks):
        for s in data["students"]:
            if s["roll_no"] == roll_no:
                s["grades"][subject] = marks
                save_data(data)
                return True, f"⭐ Grade for '{subject}' ({marks}) recorded successfully!"
        return False, "Student not found."

    def delete(self, roll_no):
        before = len(data["students"])
        data["students"] = [s for s in data["students"] if s["roll_no"] != roll_no]
        if len(data["students"]) < before:
            save_data(data)
            return True, "Student record deleted successfully."
        return False, "Student not found."


class Teacher(Persons):
    def get_role(self):
        return "teacher"

    def register(self, name, age, email, subject, emp_id):
        if not name or not email or not emp_id or not subject:
            return False, "Please fill in all required fields."
        if not Persons.validate_email(email):
            return False, "Please provide a valid email address."
        for t in data["teachers"]:
            if t["emp_id"].lower() == emp_id.lower():
                return False, f"A teacher with Employee ID '{emp_id}' already exists."
        data["teachers"].append(
            {
                "name": name,
                "age": age,
                "email": email,
                "subject": subject,
                "emp_id": emp_id,
            }
        )
        save_data(data)
        return True, f"🎉 Teacher '{name}' registered successfully!"

    def delete(self, emp_id):
        before = len(data["teachers"])
        data["teachers"] = [t for t in data["teachers"] if t["emp_id"] != emp_id]
        if len(data["teachers"]) < before:
            save_data(data)
            return True, "Teacher record deleted successfully."
        return False, "Teacher not found."


student_manager = Student()
teacher_manager = Teacher()

# ----------------------------------------------------------------------
# Sidebar Navigation
# ----------------------------------------------------------------------
with st.sidebar:
    st.markdown(
        """
        <div class="sidebar-brand">
            <div class="sidebar-brand-icon">🎓</div>
            <div class="sidebar-brand-text">EduManage</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.caption("🌊 Sky-Blue Executive Suite")
    st.markdown("<hr style='border-color: #38bdf8;'>", unsafe_allow_html=True)

    page = st.radio(
        "Navigation",
        [
            "🏠 Dashboard",
            "🧑🎓 Register Student",
            "🧑🏫 Register Teacher",
            "📚 Grade Center",
            "🔍 Student Directory",
            "👩🏫 Teacher Directory",
        ],
        label_visibility="collapsed",
    )

    st.markdown("<hr style='border-color: #38bdf8;'>", unsafe_allow_html=True)

    # Database quick action
    if len(data["students"]) == 0 and len(data["teachers"]) == 0:
        if st.button("⚡ Load Sample Demo Data"):
            seed_demo_data()
            st.rerun()

    st.markdown(
        f"""
        <div style='padding: 10px 5px; font-size: 0.82rem; color: #e0f2fe;'>
            <div>🩵 <b>Theme:</b> Sky Blue Ocean</div>
            <div style='margin-top:5px;'>💾 <b>File:</b> <code>{DATABASE}</code></div>
            <div style='margin-top:5px;'>📅 <b>Date:</b> {datetime.now().strftime('%b %d, %Y')}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ----------------------------------------------------------------------
# Hero Banner
# ----------------------------------------------------------------------
st.markdown(
    f"""
    <div class="hero-container">
        <h1 class="hero-title">🌊 EduManage Sky-Blue Suite</h1>
        <div class="hero-subtitle">
            Experience the vibrant Sky Blue & Royal Ocean academic management dashboard. Track student enrollments, faculty directories, and performance analytics with ease.
        </div>
        <div class="hero-badges">
            <span class="hero-badge">🩵 Sky Blue Theme</span>
            <span class="hero-badge">📊 Real-Time Charts</span>
            <span class="hero-badge">🔒 Persistent Database</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ----------------------------------------------------------------------
# Page 1: Dashboard
# ----------------------------------------------------------------------
if page == "🏠 Dashboard":
    total_students = len(data["students"])
    total_teachers = len(data["teachers"])
    all_grades = [m for s in data["students"] for m in s["grades"].values()]
    total_grades = len(all_grades)
    overall_avg = round(sum(all_grades) / total_grades, 1) if total_grades else 0.0

    # Key Performance Metric Cards
    c1, c2, c3, c4 = st.columns(4)
    metrics_info = [
        (c1, "🧑🎓", total_students, "Total Students"),
        (c2, "🧑🏫", total_teachers, "Faculty Members"),
        (c3, "📝", total_grades, "Grades Logged"),
        (c4, "📈", f"{overall_avg}%", "Overall Average"),
    ]

    for col, icon, val, label in metrics_info:
        with col:
            st.markdown(
                f"""
                <div class="stat-card-wrapper">
                    <div class="stat-card-header">
                        <div class="stat-card-icon">{icon}</div>
                    </div>
                    <div class="stat-card-val">{val}</div>
                    <div class="stat-card-label">{label}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.write("")
    st.write("")

    # Visual Charts & Analytics Section (VIBRANT SKY BLUE PALETTE)
    col_chart1, col_chart2 = st.columns(2)

    with col_chart1:
        st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
        st.markdown('<div class="panel-title">📊 Subject Grade Averages</div>', unsafe_allow_html=True)
        if total_grades > 0:
            subject_totals = {}
            subject_counts = {}
            for s in data["students"]:
                for sub, mark in s["grades"].items():
                    subject_totals[sub] = subject_totals.get(sub, 0) + mark
                    subject_counts[sub] = subject_counts.get(sub, 0) + 1

            sub_df = pd.DataFrame(
                [
                    {"Subject": k, "Average Marks": round(subject_totals[k] / subject_counts[k], 1)}
                    for k in subject_totals
                ]
            )

            # Bright Sky Blue Gradient Chart
            fig1 = px.bar(
                sub_df,
                x="Subject",
                y="Average Marks",
                text="Average Marks",
                color="Average Marks",
                color_continuous_scale=["#38bdf8", "#0284c7", "#e0f2fe"],
            )
            fig1.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font=dict(color="#f0f9ff", family="Plus Jakarta Sans"),
                xaxis=dict(showgrid=False),
                yaxis=dict(showgrid=True, gridcolor="rgba(56,189,248,0.2)", range=[0, 100]),
                coloraxis_showscale=False,
                margin=dict(l=10, r=10, t=10, b=10),
                height=270,
            )
            st.plotly_chart(fig1, use_container_width=True)
        else:
            st.info("No grade data available for visual analysis yet.")
        st.markdown("</div>", unsafe_allow_html=True)

    with col_chart2:
        st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
        st.markdown('<div class="panel-title">🏫 Faculty Subject Distribution</div>', unsafe_allow_html=True)
        if total_teachers > 0:
            tech_df = pd.DataFrame(data["teachers"])
            subject_counts = tech_df["subject"].value_counts().reset_index()
            subject_counts.columns = ["Subject", "Count"]

            # Vibrant Sky Blue Pie Spectrum
            fig2 = px.pie(
                subject_counts,
                names="Subject",
                values="Count",
                hole=0.5,
                color_discrete_sequence=["#38bdf8", "#7dd3fc", "#0284c7", "#bae6fd", "#0369a1"],
            )
            fig2.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font=dict(color="#f0f9ff", family="Plus Jakarta Sans"),
                margin=dict(l=10, r=10, t=10, b=10),
                height=270,
            )
            st.plotly_chart(fig2, use_container_width=True)
        else:
            st.info("No faculty registered yet.")
        st.markdown("</div>", unsafe_allow_html=True)

    # Tables Overview
    col_t1, col_t2 = st.columns(2)

    with col_t1:
        st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
        st.markdown('<div class="panel-title">🧑🎓 Recent Student Registrations</div>', unsafe_allow_html=True)
        if data["students"]:
            df_s = pd.DataFrame(data["students"])[["name", "roll_no", "age", "email"]].tail(4)
            df_s.columns = ["Name", "Roll No", "Age", "Email"]
            st.dataframe(df_s, use_container_width=True, hide_index=True)
        else:
            st.caption("No student records present.")
        st.markdown("</div>", unsafe_allow_html=True)

    with col_t2:
        st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
        st.markdown('<div class="panel-title">🧑🏫 Recent Faculty Registrations</div>', unsafe_allow_html=True)
        if data["teachers"]:
            df_t = pd.DataFrame(data["teachers"])[["name", "emp_id", "subject", "email"]].tail(4)
            df_t.columns = ["Name", "Emp ID", "Subject", "Email"]
            st.dataframe(df_t, use_container_width=True, hide_index=True)
        else:
            st.caption("No faculty records present.")
        st.markdown("</div>", unsafe_allow_html=True)

# ----------------------------------------------------------------------
# Page 2: Register Student
# ----------------------------------------------------------------------
elif page == "🧑🎓 Register Student":
    st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
    st.markdown('<div class="panel-title">🧑🎓 Enroll New Student</div>', unsafe_allow_html=True)
    st.caption("Add a new student to the academic database with verified credentials.")

    with st.form("student_reg_form", clear_on_submit=True):
        c1, c2 = st.columns(2)
        with c1:
            name = st.text_input("Full Name", placeholder="e.g. Aarav Sharma")
            age = st.number_input("Age", min_value=3, max_value=100, value=16, step=1)
        with c2:
            email = st.text_input("Email Address", placeholder="aarav@school.edu")
            roll_no = st.text_input("Roll Number", placeholder="e.g. STU-105")

        st.write("")
        submitted = st.form_submit_button("Submit Enrollment ➔")

        if submitted:
            ok, msg = student_manager.register(name, int(age), email, roll_no)
            if ok:
                st.success(msg)
            else:
                st.error(msg)

    st.markdown("</div>", unsafe_allow_html=True)

# ----------------------------------------------------------------------
# Page 3: Register Teacher
# ----------------------------------------------------------------------
elif page == "🧑🏫 Register Teacher":
    st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
    st.markdown('<div class="panel-title">🧑🏫 Register New Faculty Member</div>', unsafe_allow_html=True)
    st.caption("Assign a new faculty member with subject specialization.")

    with st.form("teacher_reg_form", clear_on_submit=True):
        c1, c2 = st.columns(2)
        with c1:
            name = st.text_input("Full Name", placeholder="e.g. Dr. Vikram Malhotra")
            age = st.number_input("Age", min_value=18, max_value=100, value=35, step=1)
            subject = st.text_input("Subject Taught", placeholder="e.g. Mathematics")
        with c2:
            email = st.text_input("Email Address", placeholder="v.malhotra@school.edu")
            emp_id = st.text_input("Employee ID", placeholder="e.g. TCH-004")

        st.write("")
        submitted = st.form_submit_button("Register Faculty Member ➔")

        if submitted:
            ok, msg = teacher_manager.register(name, int(age), email, subject, emp_id)
            if ok:
                st.success(msg)
            else:
                st.error(msg)

    st.markdown("</div>", unsafe_allow_html=True)

# ----------------------------------------------------------------------
# Page 4: Add / Update Grades
# ----------------------------------------------------------------------
elif page == "📚 Grade Center":
    st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
    st.markdown('<div class="panel-title">📚 Grade Management Center</div>', unsafe_allow_html=True)
    st.caption("Record academic evaluation results and test scores for registered students.")

    if not data["students"]:
        st.warning("⚠️ No students registered yet. Please enroll a student first.")
    else:
        student_opts = {f"{s['name']} ({s['roll_no']})": s["roll_no"] for s in data["students"]}

        with st.form("grade_entry_form", clear_on_submit=True):
            c1, c2, c3 = st.columns(3)
            with c1:
                selected_label = st.selectbox("Select Student", list(student_opts.keys()))
            with c2:
                subject = st.text_input("Subject Name", placeholder="e.g. Physics")
            with c3:
                marks = st.number_input("Marks Obtained (0-100)", min_value=0.0, max_value=100.0, value=85.0, step=0.5)

            st.write("")
            submitted = st.form_submit_button("Save Grade Entry ➔")

            if submitted:
                target_roll = student_opts[selected_label]
                ok, msg = student_manager.add_grade(target_roll, subject, marks)
                if ok:
                    st.success(msg)
                else:
                    st.error(msg)

    st.markdown("</div>", unsafe_allow_html=True)

# ----------------------------------------------------------------------
# Page 5: Student Directory
# ----------------------------------------------------------------------
elif page == "🔍 Student Directory":
    st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
    st.markdown('<div class="panel-title">🔍 Student Directory & Records</div>', unsafe_allow_html=True)

    if not data["students"]:
        st.info("No students found in database. Use the sidebar to seed demo data or register students.")
    else:
        search_query = st.text_input("🔎 Search by student name or roll number...", "")
        filtered = [
            s
            for s in data["students"]
            if search_query.lower() in s["name"].lower() or search_query.lower() in s["roll_no"].lower()
        ]

        st.markdown(f"**Found {len(filtered)} student record(s)**")
        st.write("")

        for s in filtered:
            avg_score = (
                round(sum(s["grades"].values()) / len(s["grades"]), 1)
                if s["grades"]
                else "N/A"
            )
            title_text = f"🧑🎓 {s['name']}  |  Roll: {s['roll_no']}  |  Avg Grade: {avg_score}%"

            with st.expander(title_text):
                c_left, c_right = st.columns([3, 1])

                with c_left:
                    st.markdown(
                        f"""
                        <div style='margin-bottom:10px;'>
                            <span class='role-badge-student'>STUDENT</span>
                            <span style='margin-left: 10px; font-weight:600; color:#e0f2fe;'>{s['email']}</span>
                            <span style='margin-left: 15px; color:#bae6fd;'>Age: {s['age']}</span>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )

                    st.markdown("**Academic Grades Recorded:**")
                    if s["grades"]:
                        chips_html = "".join(
                            f"""<div class="grade-chip">
                                <span class="grade-chip-subject">{sub}:</span>
                                <span class="grade-chip-score">{score}%</span>
                            </div>"""
                            for sub, score in s["grades"].items()
                        )
                        st.markdown(f"<div>{chips_html}</div>", unsafe_allow_html=True)
                    else:
                        st.caption("No subject grades logged yet.")

                with c_right:
                    st.write("")
                    if st.button("🗑️ Remove Student", key=f"del_stu_{s['roll_no']}"):
                        ok, msg = student_manager.delete(s["roll_no"])
                        if ok:
                            st.success(msg)
                            st.rerun()
                        else:
                            st.error(msg)

    st.markdown("</div>", unsafe_allow_html=True)

# ----------------------------------------------------------------------
# Page 6: Teacher Directory
# ----------------------------------------------------------------------
elif page == "👩🏫 Teacher Directory":
    st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
    st.markdown('<div class="panel-title">👩🏫 Faculty Directory</div>', unsafe_allow_html=True)

    if not data["teachers"]:
        st.info("No faculty records registered yet.")
    else:
        search_query = st.text_input("🔎 Search by faculty name or employee ID...", "")
        filtered = [
            t
            for t in data["teachers"]
            if search_query.lower() in t["name"].lower() or search_query.lower() in t["emp_id"].lower()
        ]

        st.markdown(f"**Found {len(filtered)} faculty record(s)**")
        st.write("")

        for t in filtered:
            title_text = f"🧑🏫 {t['name']}  |  Emp ID: {t['emp_id']}  |  Dept: {t['subject']}"

            with st.expander(title_text):
                c_left, c_right = st.columns([3, 1])

                with c_left:
                    st.markdown(
                        f"""
                        <div style='margin-bottom:10px;'>
                            <span class='role-badge-teacher'>FACULTY</span>
                            <span style='margin-left: 10px; font-weight:600; color:#e0f2fe;'>{t['email']}</span>
                            <span style='margin-left: 15px; color:#bae6fd;'>Age: {t['age']}</span>
                        </div>
                        <div style='margin-top:5px; color:#7dd3fc; font-weight:700;'>
                            Subject Specialization: {t['subject']}
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )

                with c_right:
                    st.write("")
                    if st.button("🗑️ Remove Faculty", key=f"del_tea_{t['emp_id']}"):
                        ok, msg = teacher_manager.delete(t["emp_id"])
                        if ok:
                            st.success(msg)
                            st.rerun()
                        else:
                            st.error(msg)

    st.markdown("</div>", unsafe_allow_html=True)
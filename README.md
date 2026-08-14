🎓 EduManage | Next-Gen School Management System 🌊
PythonStreamlitPlotlyLicense

EduManage is a modern, full-featured academic management system designed to streamline student enrollments, faculty profiles, grade tracking, and real-time performance analytics under an executive Sky-Blue Glassmorphism UI.

✨ Features & Highlights
🧑🎓 Student Enrollment: Register students with automatic email validation (@ and .) and unique roll number verification.
🧑🏫 Faculty Directory: Manage teacher records with employee IDs and subject specializations.
📊 Real-Time Analytics (Plotly):
Subject Grade Averages: Interactive bar charts for class performance.
Faculty Distribution: Donut charts showing departmental faculty breakdown.
📚 Grade Management Center: Easily assign and update test marks (0-100) with real-time class average computations.
🔍 Instant Search & Filter: Live search student and teacher records by name, roll number, or employee ID.
🔒 Data Persistence: Built on Object-Oriented Programming (OOP) design principles with a persistent JSON database (school_data.json).
🩵 Vibrant Sky-Blue UI: Custom CSS Glassmorphism styling with smooth hover animations and responsive layouts.
🛠️ Tech Stack
Component	Technology
Language	Python 3.9+
Web Framework	Streamlit
Analytics & Data	Pandas, Plotly Express
UI & Styling	Custom CSS3 (Sky-Blue Glassmorphism)
Database	JSON File Persistence
📁 Project Structure
edumanage_app/
├── app.py # Main Streamlit application & UI logic
├── school_data.json # Persistent JSON database
├── requirements.txt # Required Python libraries
└── README.md # Project documentation

🏗️ Object-Oriented Programming (OOP) Architecture
The application is built using standard Python OOP principles:

Persons (Abstract Base Class): Handles common validation logic (e.g., email validation).
Student Class: Inherits from Persons to manage student registration, grade logging, and deletion.
Teacher Class: Inherits from Persons to handle faculty enrollment and management.
🚀 Quick Start Guide
1. Install Dependencies
pip install -r requirements.txt

2. Run the Application
streamlit run app.py

The app will open automatically in your default browser at http://localhost:8501.

📜 License
Distributed under the MIT License.

Made with ❤️ using Python & Streamlit

11:48

# 🎓 EduManage | Next-Gen School Management System 🌊

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28%2B-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-5.18%2B-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

**EduManage** is a modern, full-featured academic management system designed to streamline student enrollments, faculty profiles, grade tracking, and real-time performance analytics under an executive **Sky-Blue Glassmorphism UI**.

---

## ✨ Features & Highlights

- 🧑🎓 **Student Enrollment**: Register students with automatic email validation (`@` and `.`) and unique roll number verification.
- 🧑🏫 **Faculty Directory**: Manage teacher records with employee IDs and subject specializations.
- 📊 **Real-Time Analytics (Plotly)**: 
  - **Subject Grade Averages**: Interactive bar charts for class performance.
  - **Faculty Distribution**: Donut charts showing departmental faculty breakdown.
- 📚 **Grade Management Center**: Easily assign and update test marks (0-100) with real-time class average computations.
- 🔍 **Instant Search & Filter**: Live search student and teacher records by name, roll number, or employee ID.
- 🔒 **Data Persistence**: Built on Object-Oriented Programming (OOP) design principles with a persistent JSON database (`school_data.json`).
- 🩵 **Vibrant Sky-Blue UI**: Custom CSS Glassmorphism styling with smooth hover animations and responsive layouts.

---

## 🛠️ Tech Stack

| Component | Technology |
| :--- | :--- |
| **Language** | Python 3.9+ |
| **Web Framework** | Streamlit |
| **Analytics & Data** | Pandas, Plotly Express |
| **UI & Styling** | Custom CSS3 (Sky-Blue Glassmorphism) |
| **Database** | JSON File Persistence |

---

## 📁 Project Structure

```text
edumanage_app/
│
├── app.py              # Main Streamlit application & UI logic
├── school_data.json    # Persistent JSON database
├── requirements.txt    # Required Python libraries
└── README.md           # Project documentation
🏗️ Object-Oriented Programming (OOP) Architecture
The application is built using standard Python OOP principles:

Persons (Abstract Base Class): Handles common validation logic (e.g., email validation).
Student Class: Inherits from Persons to manage student registration, grade logging, and deletion.
Teacher Class: Inherits from Persons to handle faculty enrollment and management.
🚀 Quick Start Guide
Prerequisites
Make sure you have Python 3.9 or higher installed on your system.

1. Clone the Repository
bash


git clone https://github.com/your-username/edumanage-school-system.git
cd edumanage-school-system
2. Install Dependencies
bash


pip install -r requirements.txt
3. Run the Application
bash


streamlit run app.py
The app will open automatically in your default browser at http://localhost:8501.

🤝 Contributing
Contributions, issues, and feature requests are welcome! Feel free to check the issues page.

📜 License
Distributed under the MIT License.

Made with ❤️ using Python & Streamlit

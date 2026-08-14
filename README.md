# 🎓 EduManage – Sky Blue School Management System

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Streamlit-1.x-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit">
  <img src="https://img.shields.io/badge/Pandas-Data%20Analysis-150458?style=for-the-badge&logo=pandas&logoColor=white" alt="Pandas">
  <img src="https://img.shields.io/badge/Plotly-Interactive%20Charts-3F4F75?style=for-the-badge&logo=plotly&logoColor=white" alt="Plotly">
  <img src="https://img.shields.io/badge/OOP-Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="OOP">
  <img src="https://img.shields.io/badge/Database-JSON-000000?style=for-the-badge&logo=json&logoColor=white" alt="JSON">
</p>

<p align="center">
  <b>🌊 A modern, vibrant Sky-Blue academic management dashboard built with Python and Streamlit.</b>
</p>

---

## 📌 About The Project

**EduManage** is a complete School Management System designed to manage students, teachers, academic grades, and performance analytics through a beautiful and interactive web dashboard.

The application is built using **Python, Streamlit, Object-Oriented Programming (OOP), JSON-based data persistence, Pandas, and Plotly**.

It provides an easy-to-use interface for managing academic records without requiring a complex database setup.

---

## ✨ Key Features

### 🏠 Dashboard

* Total student count
* Total faculty members
* Number of grades recorded
* Overall academic average
* Subject-wise grade analytics
* Faculty subject distribution
* Recent student registrations
* Recent faculty registrations

### 🧑‍🎓 Student Management

* Register new students
* Validate student email
* Generate unique roll numbers
* Search students
* View student academic records
* View subject-wise grades
* Calculate average student performance
* Delete student records

### 🧑‍🏫 Teacher Management

* Register faculty members
* Assign subject specialization
* Generate unique employee IDs
* Search faculty members
* View faculty information
* Delete faculty records

### 📚 Grade Center

* Select registered students
* Add subject grades
* Update existing grades
* Marks validation between 0–100
* Automatic academic performance calculation

### 📊 Interactive Analytics

* Subject-wise average marks bar chart
* Faculty subject distribution donut chart
* Interactive Plotly visualizations
* Real-time dashboard statistics

### 💾 Data Persistence

* JSON-based local database
* Automatic data saving
* Data remains available after restarting the application
* Demo data can be loaded with one click

---

## 🎨 UI Highlights

EduManage uses a modern **Sky Blue + Royal Sapphire** design.

### Design Features

* 🌊 Vibrant Sky-Blue theme
* 💎 Glassmorphism-style panels
* ✨ Gradient backgrounds
* 🔵 Modern metric cards
* 📊 Interactive charts
* 🎓 Professional academic dashboard
* 📱 Responsive Streamlit layout
* 🧭 Sidebar navigation
* 🔍 Search functionality

---

## 🛠️ Technologies Used

| Technology   | Purpose                         |
| ------------ | ------------------------------- |
| 🐍 Python    | Core programming language       |
| 🎈 Streamlit | Web application & dashboard     |
| 🐼 Pandas    | Data processing & analysis      |
| 📊 Plotly    | Interactive charts              |
| 🗂️ JSON     | Local database persistence      |
| 🧱 OOP       | Application architecture        |
| 📁 pathlib   | File and database handling      |
| 📅 datetime  | Date management                 |
| 🔤 ABC       | Abstract classes and OOP design |

---

## 🧠 OOP Concepts Used

This project demonstrates important Python Object-Oriented Programming concepts.

### Abstract Base Class

```python
class Persons(ABC):
    @abstractmethod
    def get_role(self):
        pass
```

### Inheritance

```text
              Persons
                 │
        ┌────────┴────────┐
        │                 │
     Student           Teacher
```

### Encapsulation & Methods

Student and Teacher classes contain methods for:

* Registration
* Deletion
* Grade management
* Validation
* Role management

---

## 📂 Project Structure

```text
EduManage/
│
├── app.py
├── school_data.json
├── requirements.txt
└── README.md
```

### Files Description

**app.py**
Main Streamlit application containing UI, OOP models, data management, dashboard, forms, and analytics.

**school_data.json**
Local JSON file used for persistent student and teacher data.

**requirements.txt**
Contains all required Python libraries.

**README.md**
Project documentation.

---

## 🚀 Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/EduManage.git
```

### 2️⃣ Open the Project

```bash
cd EduManage
```

### 3️⃣ Create a Virtual Environment

```bash
python -m venv venv
```

### 4️⃣ Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

### 5️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 6️⃣ Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

---

## 📦 Requirements

Create a `requirements.txt` file:

```text
streamlit
pandas
plotly
```

---

## 🖥️ Application Pages

### 🏠 Dashboard

The dashboard provides an overview of the complete academic system.

It displays:

* 👨‍🎓 Total Students
* 👩‍🏫 Faculty Members
* 📝 Grades Logged
* 📈 Overall Average
* 📊 Subject Analytics
* 🏫 Faculty Distribution

---

### 🧑‍🎓 Register Student

Students can be registered using:

* Full Name
* Age
* Email
* Roll Number

The system automatically checks whether the roll number already exists.

---

### 🧑‍🏫 Register Teacher

Faculty members can be registered using:

* Full Name
* Age
* Email
* Subject
* Employee ID

Duplicate Employee IDs are prevented.

---

### 📚 Grade Center

Teachers/admins can record student performance by entering:

* Student
* Subject
* Marks

Marks are restricted to:

```text
0 – 100
```

---

### 🔍 Student Directory

The Student Directory provides:

* Student search
* Roll number search
* Email information
* Age
* Academic grades
* Average marks
* Delete option

---

### 👩‍🏫 Teacher Directory

The Faculty Directory provides:

* Teacher search
* Employee ID search
* Email
* Age
* Subject specialization
* Delete option

---

## 📊 Data Flow

```text
User
  │
  ▼
Streamlit Interface
  │
  ▼
Student / Teacher Classes
  │
  ▼
Validation & Processing
  │
  ▼
JSON Database
  │
  ▼
Dashboard & Analytics
  │
  ▼
Plotly Visualizations
```

---

## 🔐 Data Validation

The application includes basic validation such as:

* Required field validation
* Email validation
* Duplicate student roll number prevention
* Duplicate teacher employee ID prevention
* Marks validation
* Student existence validation
* Teacher existence validation

---

## 🌱 Future Improvements

The project can be extended with:

* 🔐 User authentication & login
* 👨‍💼 Admin dashboard
* 🗄️ MySQL/PostgreSQL database
* 📄 PDF report generation
* 📧 Email notifications
* 📱 Mobile-friendly improvements
* 📈 Advanced student analytics
* 🏆 Student ranking system
* 📅 Attendance management
* 💰 Fee management
* 📚 Course & subject management
* ☁️ Cloud deployment
* 🤖 AI-based student performance prediction

---

## 💡 Learning Outcomes

Through this project, I practiced:

* Python programming
* Object-Oriented Programming
* Abstract classes
* Inheritance
* File handling
* JSON data management
* Streamlit application development
* Pandas data analysis
* Plotly visualization
* Form handling
* Data validation
* Dashboard design
* CRUD-style operations
* Git & GitHub project management

---

## 🎯 Project Goal

> **"Build simple, practical and beautiful software solutions using Python."**

EduManage was created to combine **Python programming, OOP, data management, analytics, and modern UI design** into one practical academic management application.

---

## 👩‍💻 Developer

### **Suhani Gupta**

🐍 Python Developer | 🤖 AI/ML Enthusiast | 💻 Computer Science Student

**Focus Areas:**

```text
Python
Artificial Intelligence
Machine Learning
Deep Learning
Data Science
Streamlit
```

---

## ⭐ Support

If you found this project useful or interesting, consider giving the repository a ⭐ on GitHub.

---

<p align="center">
  <b>🌊 EduManage — Manage. Analyze. Improve. 🎓</b>
</p>

<p align="center">
  Made with ❤️ using Python & Streamlit
</p>

# 🎓 Student Record Management Web Portal

An interactive full-stack web portal built with **FastAPI** and **Streamlit** to manage student academic records. This project wraps the Object-Oriented Python backend (`Student` and `StudentManager`) into a RESTful API and connects it to a decoupled Streamlit frontend.

---

## 🎥 Demo Video
- **Screen-Recorded Demo:** [Watch Full Working Demonstration](https://your-demo-video-link-here) *(or view `demo.mp4` directly in this repository)*

---

## ✨ Features
- **Decoupled Backend & Frontend:** All business logic and file handling stay inside the FastAPI backend; Streamlit communicates exclusively via REST API calls (`GET`, `POST`, `PUT`, `DELETE`).
- **Student CRUD Operations:** Add, view, search (by Roll Number), update, and delete student records.
- **Sorting & Rankings:** Sort records by marks or name, filter by department, view department-wise bar charts, and highlight the Top 3 highest-scoring students.
- **Automated Summary Report:** Generates a timestamped academic summary report saved permanently to `data/report.txt` with one-click download support in the UI.
- **Persistent JSON Storage:** Automatically loads and saves student records in `data/students.json`.
- **Validation & Error Handling:** Prevents duplicate Roll Numbers, invalid age/marks ranges, and missing records with clean HTTP error codes (`400`, `404`) and UI alerts.
- **Interactive API Docs:** Built-in Swagger UI (`/docs`) and ReDoc (`/redoc`) for testing endpoints.

---

## 🛠️ Technologies Used
- **Backend:** Python 3.10+, FastAPI, Uvicorn, Pydantic
- **Frontend:** Streamlit, Requests, Pandas
- **Data Storage:** JSON (`data/students.json`) & Plain Text (`data/report.txt`)

---

## 📂 Folder Structure
```text
StudentRecordPortal/
├── backend/
│   ├── student.py          # Student OOP model & attribute validation
│   ├── student_manager.py  # Business logic, JSON persistence & report generation
│   ├── schemas.py          # Pydantic request validation schemas
│   └── api.py              # FastAPI REST endpoints
├── frontend/
│   └── app.py              # Streamlit interactive web portal
├── data/
│   ├── students.json       # Persistent JSON storage (with sample data)
│   └── report.txt          # Generated summary report
├── requirements.txt        # Project dependencies
└── README.md               # Project documentation
```

---

## ⚙️ Setup & Installation

### 1. Clone the Repository
```bash
git clone https://github.com<your-username>/StudentRecordPortal.git
cd StudentRecordPortal
```

### 2. Install Dependencies
```bash
python -m pip install -r requirements.txt
```

---

## ▶️ How to Run the Project

Open **two separate terminals** inside the root `StudentRecordPortal/` directory:

### Terminal 1 — Start the FastAPI Backend
```bash
python -m uvicorn backend.api:app --reload
```
- **API Base URL:** `http://127.0.0.1:8000`
- **Swagger UI Documentation:** `http://127.0.0`
- **ReDoc Documentation:** `http://127.0.0`

### Terminal 2 — Start the Streamlit Frontend
```bash
python -m streamlit run frontend/app.py
```
- **Streamlit Web Portal:** `http://localhost:8501`

---

## 📡 API Endpoint Documentation

| Method | Endpoint | Description | Parameters / Request Body |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | Health check to confirm backend status | None |
| `POST` | `/students` | Add a new student record | JSON (`roll_no`, `name`, `age`, `department`, `marks`) |
| `GET` | `/students` | Get all student records | Optional query: `?sort_by=marks` or `?sort_by=name` |
| `GET` | `/students/top` | Get Top N highest-scoring students | Optional query: `?limit=3` |
| `GET` | `/students/{roll_no}` | Search for a student by Roll Number | Path param: `roll_no` |
| `PUT` | `/students/{roll_no}` | Update an existing student's details | Path param: `roll_no` + optional JSON fields |
| `DELETE` | `/students/{roll_no}` | Delete a student record | Path param: `roll_no` |
| `POST` | `/report` | Generate summary report & save to `data/report.txt` | None |

### Sample Request Body (`POST /students`)
```json
{
  "roll_no": "CS-201",
  "name": "Hamza Tariq",
  "age": 21,
  "department": "CS",
  "marks": 89.5
}
```

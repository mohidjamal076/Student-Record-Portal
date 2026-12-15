import requests
import pandas as pd
import streamlit as st

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="Student Record Portal", layout="wide")
st.title("Student Record Management Portal")

menu = st.sidebar.radio(
    "Menu",
    [
        "View Students",
        "Add Student",
        "Search Student",
        "Update Student",
        "Delete Student",
        "Generate Report"
    ]
)

# 1. VIEW STUDENTS
if menu == "View Students":
    st.subheader("All Student Records")
    sort_choice = st.selectbox("Sort Records By", ["Default", "marks", "name"])

    with st.spinner("Loading student records..."):
        try:
            params = {} if sort_choice == "Default" else {"sort_by": sort_choice}
            res = requests.get(f"{API_URL}/students", params=params, timeout=5)

            if res.status_code == 200:
                students = res.json()
                if not students:
                    st.info("No student records found.")
                else:
                    df = pd.DataFrame(students)
                    st.dataframe(df, use_container_width=True)

                    col1, col2 = st.columns(2)
                    with col1:
                        st.write("**Students per Department**")
                        st.bar_chart(df["department"].value_counts())

                    with col2:
                        st.write("**Top 3 Highest-Scoring Students**")
                        top_res = requests.get(f"{API_URL}/students/top", timeout=5)
                        if top_res.status_code == 200:
                            st.table(pd.DataFrame(top_res.json()))
            else:
                st.error(res.json().get("detail", "Failed to fetch records."))
        except Exception:
            st.error("Cannot connect to backend. Please make sure FastAPI is running.")

# 2. ADD STUDENT
elif menu == "Add Student":
    st.subheader("Add a New Student")

    roll_no = st.text_input("Roll Number")
    name = st.text_input("Full Name")
    age = st.number_input("Age", min_value=5, max_value=100, value=20)
    department = st.text_input("Department (e.g., CS, SE, AI)")
    marks = st.number_input("Marks (0 - 100)", min_value=0.0, max_value=100.0, value=80.0)

    if st.button("Add Student"):
        payload = {
            "roll_no": roll_no,
            "name": name,
            "age": age,
            "department": department,
            "marks": marks
        }
        with st.spinner("Saving student..."):
            try:
                res = requests.post(f"{API_URL}/students", json=payload, timeout=5)
                if res.status_code == 200:
                    st.success("Student added successfully!")
                else:
                    st.error(res.json().get("detail", "Could not add student."))
            except Exception:
                st.error("Cannot connect to backend.")

# 3. SEARCH STUDENT
elif menu == "Search Student":
    st.subheader("Search Student by Roll Number")
    roll_no = st.text_input("Enter Roll Number")

    if st.button("Search"):
        if not roll_no.strip():
            st.warning("Please enter a Roll Number.")
        else:
            with st.spinner("Searching..."):
                try:
                    res = requests.get(f"{API_URL}/students/{roll_no.strip()}", timeout=5)
                    if res.status_code == 200:
                        st.success("Student Found")
                        st.json(res.json())
                    else:
                        st.error(res.json().get("detail", "Student not found."))
                except Exception:
                    st.error("Cannot connect to backend.")

# 4. UPDATE STUDENT
elif menu == "Update Student":
    st.subheader("Update Existing Student")
    roll_no = st.text_input("Enter Roll Number to Update")

    name = st.text_input("New Name (leave blank to keep unchanged)")
    age = st.number_input("New Age (0 to keep unchanged)", min_value=0, max_value=100, value=0)
    department = st.text_input("New Department (leave blank to keep unchanged)")
    marks = st.number_input("New Marks (-1 to keep unchanged)", min_value=-1.0, max_value=100.0, value=-1.0)

    if st.button("Update Student"):
        if not roll_no.strip():
            st.warning("Please enter a Roll Number.")
        else:
            payload = {
                "name": name if name.strip() else None,
                "age": age if age > 0 else None,
                "department": department if department.strip() else None,
                "marks": marks if marks >= 0 else None
            }
            with st.spinner("Updating record..."):
                try:
                    res = requests.put(
                        f"{API_URL}/students/{roll_no.strip()}",
                        json=payload,
                        timeout=5
                    )
                    if res.status_code == 200:
                        st.success("Student updated successfully!")
                    else:
                        st.error(res.json().get("detail", "Update failed."))
                except Exception:
                    st.error("Cannot connect to backend.")

# 5. DELETE STUDENT
elif menu == "Delete Student":
    st.subheader("Delete a Student Record")
    roll_no = st.text_input("Enter Roll Number to Delete")

    if st.button("Delete Student"):
        if not roll_no.strip():
            st.warning("Please enter a Roll Number.")
        else:
            with st.spinner("Deleting record..."):
                try:
                    res = requests.delete(f"{API_URL}/students/{roll_no.strip()}", timeout=5)
                    if res.status_code == 200:
                        st.success("Student deleted successfully!")
                    else:
                        st.error(res.json().get("detail", "Delete failed."))
                except Exception:
                    st.error("Cannot connect to backend.")

# 6. GENERATE REPORT
elif menu == "Generate Report":
    st.subheader("Generate Summary Report")

    if st.button("Generate Report"):
        with st.spinner("Generating report..."):
            try:
                res = requests.post(f"{API_URL}/report", timeout=5)
                if res.status_code == 200:
                    report_text = res.json()["report"]
                    st.success("Report generated and saved to data/report.txt!")
                    st.text(report_text)
                    st.download_button(
                        label="Download report.txt",
                        data=report_text,
                        file_name="report.txt",
                        mime="text/plain"
                    )
                else:
                    st.error("Failed to generate report.")
            except Exception:
                st.error("Cannot connect to backend.")

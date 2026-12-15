import json
import os
from datetime import datetime
from student import Student


def get_student_marks(student):
    return student.get_marks()


def get_student_name(student):
    return student.get_name().lower()


class StudentManager:
    def __init__(self, data_file="students.json", report_file="report.txt"):
        self.data_file = data_file
        self.report_file = report_file
        self.students = []
        self.load_students()

    def load_students(self):
        if not os.path.exists(self.data_file):
            self.students = []
            self.save_students()
            return

        try:
            with open(self.data_file, "r", encoding="utf-8") as file:
                raw_data = json.load(file)

            self.students = []
            for item in raw_data:
                student = Student.from_dict(item)
                self.students.append(student)

        except Exception as error:
            print(f"Warning: Could not load '{self.data_file}' ({error}). Starting fresh.")
            self.students = []

    def save_students(self):
        data_to_save = []
        for student in self.students:
            data_to_save.append(student.to_dict())

        try:
            with open(self.data_file, "w", encoding="utf-8") as file:
                json.dump(data_to_save, file, indent=4)
        except Exception as error:
            print(f"Error saving file: {error}")

    def search_student(self, roll_no):
        target = roll_no.strip().lower()
        for student in self.students:
            if student.get_roll_no().lower() == target:
                return student
        return None

    def add_student(self, student):
        if self.search_student(student.get_roll_no()) is not None:
            raise ValueError(f"Student with Roll Number '{student.get_roll_no()}' already exists.")
        self.students.append(student)
        self.save_students()


    def get_all_students(self, sort_by=None):
        if sort_by == "marks":
            return sorted(self.students, key=get_student_marks, reverse=True)
        elif sort_by == "name":
            return sorted(self.students, key=get_student_name)
        else:
            return list(self.students)

    def get_top_students(self, n=3):
        sorted_list = sorted(self.students, key=get_student_marks, reverse=True)
        return sorted_list[:n]

    def update_student(self, roll_no, name=None, age=None, department=None, marks=None):
        student = self.search_student(roll_no)
        if student is None:
            return False

        if name is not None and name.strip() != "":
            student.set_name(name)
        if age is not None:
            student.set_age(age)
        if department is not None and department.strip() != "":
            student.set_department(department)
        if marks is not None:
            student.set_marks(marks)

        self.save_students()
        return True

    def delete_student(self, roll_no):
        student = self.search_student(roll_no)
        if student is None:
            return False

        self.students.remove(student)
        self.save_students()
        return True

    def generate_report(self):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        total_students = len(self.students)

        dept_counts = {}
        for student in self.students:
            dept = student.get_department()
            if dept in dept_counts:
                dept_counts[dept] = dept_counts[dept] + 1
            else:
                dept_counts[dept] = 1

        report = "==========================================\n"
        report += "      STUDENT RECORD SUMMARY REPORT       \n"
        report += "==========================================\n"
        report += f"Generated On   : {timestamp}\n"
        report += f"Total Students : {total_students}\n\n"
        report += "--- Students by Department ---\n"

        if len(dept_counts) > 0:
            for dept in sorted(dept_counts):
                report += f"  - {dept}: {dept_counts[dept]}\n"
        else:
            report += "  No department records available.\n"

        report += "\n--- Top Scorer ---\n"
        if len(self.students) > 0:
            top_student = self.students[0]
            for student in self.students:
                if student.get_marks() > top_student.get_marks():
                    top_student = student

            report += (
                f"  {top_student.get_name()} (Roll No: {top_student.get_roll_no()}) - "
                f"{top_student.get_department()} | Marks: {top_student.get_marks():.2f}\n"
            )
        else:
            report += "  No student records available.\n"

        report += "==========================================\n"

        try:
            with open(self.report_file, "w", encoding="utf-8") as file:
                file.write(report)
        except Exception as error:
            print(f"Error writing report: {error}")

        return report

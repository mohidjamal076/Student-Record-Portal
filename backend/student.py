class Student:
    def __init__(self, roll_no, name, age, department, marks):
        self.__roll_no = ""
        self.__name = ""
        self.__age = 0
        self.__department = ""
        self.__marks = 0.0

        self.set_roll_no(roll_no)
        self.set_name(name)
        self.set_age(age)
        self.set_department(department)
        self.set_marks(marks)

    # --- Getters ---
    def get_roll_no(self):
        return self.__roll_no

    def get_name(self):
        return self.__name

    def get_age(self):
        return self.__age

    def get_department(self):
        return self.__department

    def get_marks(self):
        return self.__marks

    # --- Setters ---
    def set_roll_no(self, roll_no):
        cleaned = str(roll_no).strip()
        if not cleaned:
            raise ValueError("Roll number cannot be empty.")
        self.__roll_no = cleaned

    def set_name(self, name):
        cleaned = " ".join(str(name).strip().split())
        if not cleaned or not cleaned.replace(" ", "").isalpha():
            raise ValueError("Name must contain letters only.")
        self.__name = cleaned

    def set_age(self, age):
        age = int(age)
        if age < 15 or age > 100:
            raise ValueError("Age must be between 15 and 100.")
        self.__age = age

    def set_department(self, department):
        cleaned = " ".join(str(department).strip().split())
        if not cleaned or not cleaned.replace(" ", "").isalpha():
            raise ValueError("Department must contain letters only.")
        self.__department = cleaned

    def set_marks(self, marks):
        marks = float(marks)
        if marks < 0.0 or marks > 100.0:
            raise ValueError("Marks must be between 0 and 100.")
        self.__marks = marks

    def to_dict(self):
        return {
            "roll_no": self.get_roll_no(),
            "name": self.get_name(),
            "age": self.get_age(),
            "department": self.get_department(),
            "marks": self.get_marks(),
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            roll_no=data["roll_no"],
            name=data["name"],
            age=data["age"],
            department=data["department"],
            marks=data["marks"],
        )

    def __str__(self):
        return (
            f"Roll No: {self.get_roll_no():<10} | "
            f"Name: {self.get_name():<18} | "
            f"Age: {self.get_age():<4} | "
            f"Dept: {self.get_department():<12} | "
            f"Marks: {self.get_marks():.2f}"
        )

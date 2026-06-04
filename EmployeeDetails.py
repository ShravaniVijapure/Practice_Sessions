from flask import Flask
from abc import ABC, abstractmethod

app = Flask(__name__)


class Employee(ABC):

    def __init__(self, emp_id, emp_name, emp_salary):
        self.emp_id = emp_id
        self.emp_name = emp_name
        self.emp_salary = emp_salary

    def display_details(self):
        return f"ID: {self.emp_id}, Name: {self.emp_name}, Salary: {self.emp_salary}"

    @abstractmethod
    def get_role(self):
        pass


class Developer(Employee):

    def __init__(self, emp_id, emp_name, emp_salary, programming_language):
        super().__init__(emp_id, emp_name, emp_salary)
        self.programming_language = programming_language

    def get_role(self):
        return "Developer"

    def show_developer_details(self):
        return f"Programming Language: {self.programming_language}"


class Tester(Employee):

    def __init__(self, emp_id, emp_name, emp_salary, qa_tool):
        super().__init__(emp_id, emp_name, emp_salary)
        self.qa_tool = qa_tool

    def get_role(self):
        return "Tester"

    def show_tester_details(self):
        return f"QA Tool: {self.qa_tool}"


# Objects
dev = Developer(101, "Shravani", 50000, "Python")
tester = Tester(102, "Rahul", 45000, "Selenium")


@app.route("/")
def home():
    return """
    <h2>Employee Management API</h2>
    <p>Available Routes:</p>
    <ul>
        <li>/developer</li>
        <li>/tester</li>
    </ul>
    """


@app.route("/developer")
def developer_details():
    return (
        f"{dev.display_details()}<br>"
        f"{dev.show_developer_details()}<br>"
        f"Role: {dev.get_role()}"
    )


@app.route("/tester")
def tester_details():
    return (
        f"{tester.display_details()}<br>"
        f"{tester.show_tester_details()}<br>"
        f"Role: {tester.get_role()}"
    )


app.run(debug=True)


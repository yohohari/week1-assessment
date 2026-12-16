import csv
from pathlib import Path


def bonus(salary, rate=0.1, *extras, **options):
    result = salary * rate + sum(extras)
    if "cap" in options:
        result = min(result, options["cap"])
    return result


class InvalidSalaryError(Exception):
    pass


class Employee:
    def __init__(self, name, salary):
        if salary < 0:
            raise InvalidSalaryError(f"Invalid salary: {salary}")
        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def get_details(self):
        return f"Name: {self.name}, Salary: {self.salary}"


class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def get_details(self):
        return f"{super().get_details()}, Team size: {self.team_size}"


with Path(__file__).with_name("employees.csv").open(
    newline="", encoding="utf-8"
) as csv_file:
    employees = list(csv.DictReader(csv_file))

above_50000 = [
    employee["name"]
    for employee in employees
    if int(employee["salary"]) > 50000
]
raised_salaries = list(
    map(lambda employee: int(employee["salary"]) * 1.1, employees)
)
chennai_employees = list(
    filter(lambda employee: employee["city"] == "Chennai", employees)
)

print(f"Above 50000: {above_50000}")
print(f"Chennai: {[employee['name'] for employee in chennai_employees]}")

for salary in [int(employee["salary"]) for employee in employees] + [0]:
    if salary == 0:
        continue
    if salary > 85000:
        break

try:
    Employee("Invalid", -500)
except InvalidSalaryError as error:
    print(f"Error: {error}")
finally:
    print("Transaction finished")

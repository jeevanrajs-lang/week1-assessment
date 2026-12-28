
import csv

with open("data/employees.csv", encoding="utf-8-sig") as f:
    employees = list(csv.DictReader(f))

for e in employees:
    e["salary"] = int(e["salary"])

def bonus(salary, rate=0.1, *extras, **options):
    result = salary * rate + sum(extras)
    if "cap" in options:
        result = min(result, options["cap"])
    return result



class InvalidSalaryError(Exception):
    pass


# Employee class
class Employee:
    def __init__(self, name, salary):
        if salary < 0:
            raise InvalidSalaryError(f"Invalid salary: {salary}")
        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def get_details(self):
        return f"{self.name}: {self.salary}"


# Manager class
class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def get_details(self):
        return f"{self.name}: {self.salary}, Team: {self.team_size}"


# Demonstrate functions and classes
print("Bonus:", bonus(50000, 0.1, 1000, cap=5500))

emp = Employee("Arun", 30000)
print("Annual salary:", emp.annual_salary())

manager = Manager("Rahul", 60000, 5)
print("Manager:", manager.get_details())


# List comprehension
above = [e["name"] for e in employees if e["salary"] > 50000]
print("Above 50000:", above)


# Map and lambda
raises = list(map(lambda e: round(e["salary"] * 1.1, 2), employees))
print("After 10% raise:", raises)


# Filter
chennai = list(filter(lambda e: e["city"] == "Chennai", employees))
print("Chennai:", [e["name"] for e in chennai])


# Continue and break
for salary in [0] + [e["salary"] for e in employees]:
    if salary == 0:
        print("Skipped salary:", salary)
        continue

    print("Salary:", salary)

    if salary > 85000:
        print("Loop stopped at:", salary)
        break


# Exception handling
try:
    Employee("Test", -500)
except InvalidSalaryError as e:
    print("Error:", e)
finally:
    print("Transaction finished")
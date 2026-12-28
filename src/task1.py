import csv
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data" / "employees.csv"


def bonus(salary, rate=0.1, *extras, **options):
    """Return salary * rate plus extras, limited by options['cap'] if given."""
    total = salary * rate + sum(extras)
    if "cap" in options:
        total = min(total, options["cap"])
    return total


class InvalidSalaryError(Exception):
    """Raised when a salary is negative."""


class Employee:
    def __init__(self, name, salary):
        if salary < 0:
            raise InvalidSalaryError(f"Invalid salary: {salary}")
        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12  # salary is treated as monthly

    def get_details(self):
        return f"{self.name}: {self.salary} per month"


class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)  # reuse the parent's validation
        self.team_size = team_size

    def get_details(self):
        return f"{super().get_details()}, manages {self.team_size}"


def main():
    with DATA.open(newline="") as f:
        rows = [{**r, "salary": int(r["salary"])} for r in csv.DictReader(f)]

    print("Bonus:", bonus(50000))
    print("Bonus with extras and cap:", bonus(50000, 0.2, 1000, 500, cap=11000))

    emp = Employee("Arun", 30000)
    print(emp.get_details(), "| annual:", emp.annual_salary())
    print(Manager("Divya", 75000, team_size=4).get_details())

    try:
        Employee("Test", -500)
    except InvalidSalaryError as e:
        print("Error:", e)
    finally:
        print("Transaction finished")

    above = [r["name"] for r in rows if r["salary"] > 50000]
    print("Above 50000:", above)

    # round() avoids floating point noise such as 33000.000000000004
    raised = list(map(lambda r: (r["name"], round(r["salary"] * 1.1)), rows))
    print("After 10% raise:", raised)

    chennai = list(filter(lambda r: r["city"] == "Chennai", rows))
    print("Chennai:", [r["name"] for r in chennai])

    # the data has no 0 salary, so one is added to demonstrate continue
    for r in [{"name": "Unpaid", "salary": 0}] + rows:
        if r["salary"] == 0:
            continue
        print("Checked:", r["name"], r["salary"])
        if r["salary"] > 85000:
            break


if __name__ == "__main__":
    main()
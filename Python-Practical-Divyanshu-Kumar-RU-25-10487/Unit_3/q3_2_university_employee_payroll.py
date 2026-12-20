"""
Name: Divyanshu Kumar
Roll Number: RU-25-10487
Unit: 3
Question Number: 3.2 - University Employee & Payroll System
"""


class Employee:
    def __init__(self, emp_id: str, name: str, department: str, base_salary: float):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = float(base_salary)

    def calculate_salary(self) -> float:
        return self.base_salary

    def display_info(self) -> str:
        return (
            f"{self.emp_id:<8} | {self.name:<18} | {self.department:<12} | "
            f"{self.__class__.__name__:<18} | Rs.{self.calculate_salary():>10.2f}"
        )


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self) -> float:
        return self.base_salary + self.hra + self.da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0.0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self) -> float:
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_factor):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_factor = attendance_factor

    def calculate_salary(self) -> float:
        return self.base_salary * self.attendance_factor


def main() -> None:
    employees = [
        FullTimeEmployee("E101", "Aarav Sharma", "CSE", 55000, 11000, 5500, 5000),
        PartTimeEmployee("E102", "Neha Verma", "Maths", 600, 45),
        Intern("E103", "Divyanshu Kumar", "AI & ML", 15000, 0.95),
        FullTimeEmployee("E104", "Rohan Singh", "ECE", 50000, 10000, 5000, 3000),
    ]

    print("=" * 80)
    print("                     MONTHLY PAYROLL REPORT")
    print("=" * 80)
    total_expenditure = 0.0
    for emp in employees:
        print(emp.display_info())
        total_expenditure += emp.calculate_salary()
    print("-" * 80)
    print(f"Total Monthly Payroll Expenditure: Rs.{total_expenditure:.2f}")
    print("=" * 80)


if __name__ == "__main__":
    main()

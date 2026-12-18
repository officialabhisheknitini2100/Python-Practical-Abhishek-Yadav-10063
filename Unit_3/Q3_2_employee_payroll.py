# Name: Abhishek Yadav
# Roll Number: 10063
# Unit: 3
# Question Number: 3.2
# University Employee & Payroll System

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = float(base_salary)

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return (f"ID: {self.emp_id} | Name: {self.name} | "
                f"Department: {self.department} | Salary: Rs.{self.calculate_salary():,.2f}")

class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra, self.da, self.bonus = float(hra), float(da), float(bonus)

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate, self.hours_worked = float(hourly_rate), float(hours_worked)

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_factor):
        super().__init__(emp_id, name, department, 0)
        self.stipend = float(stipend)
        self.attendance_factor = float(attendance_factor)

    def calculate_salary(self):
        return self.stipend * self.attendance_factor

def main():
    employees = [
        FullTimeEmployee("E101", "Aarav", "IT", 30000, 6000, 3000, 2500),
        PartTimeEmployee("E102", "Diya", "Library", 250, 60),
        Intern("E103", "Kabir", "AI Lab", 10000, 0.90),
    ]
    print("MONTHLY PAYROLL REPORT")
    total = 0
    for employee in employees:
        print(employee.display_info())
        total += employee.calculate_salary()
    print("-" * 65)
    print(f"Total monthly expenditure: Rs.{total:,.2f}")

if __name__ == "__main__":
    main()

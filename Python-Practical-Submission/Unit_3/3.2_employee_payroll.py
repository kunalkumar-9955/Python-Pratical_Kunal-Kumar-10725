# Name: Kunal Kumar | Roll No: RU-25-10725 | Unit: 3 | Question: 3.2
"""Employee payroll using inheritance, overriding, and polymorphism."""

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id, self.name, self.department = emp_id, name, department
        self.base_salary = float(base_salary)
    def calculate_salary(self): return self.base_salary
    def display_info(self): return f"{self.emp_id} | {self.name} | {self.department}"

class FullTimeEmployee(Employee):
    def __init__(self, *args, hra, da, bonus):
        super().__init__(*args); self.hra, self.da, self.bonus = hra, da, bonus
    def calculate_salary(self): return self.base_salary + self.hra + self.da + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate, self.hours_worked = hourly_rate, hours_worked
    def calculate_salary(self): return self.hourly_rate * self.hours_worked

class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_factor):
        super().__init__(emp_id, name, department, 0)
        self.stipend, self.attendance_factor = stipend, attendance_factor
    def calculate_salary(self): return self.stipend * self.attendance_factor

def main():
    employees = [
        FullTimeEmployee("E101","Aarav","IT",40000,hra=8000,da=4000,bonus=5000),
        PartTimeEmployee("E102","Diya","Support",300,60),
        Intern("E103","Kabir","AI",12000,0.90),
    ]
    print("MONTHLY PAYROLL REPORT")
    total = 0
    for emp in employees:
        salary = emp.calculate_salary()
        total += salary
        print(emp.display_info(), f"| Salary: Rs.{salary:,.2f}")
    print(f"Total monthly expenditure: Rs.{total:,.2f}")

if __name__ == "__main__":
    main()

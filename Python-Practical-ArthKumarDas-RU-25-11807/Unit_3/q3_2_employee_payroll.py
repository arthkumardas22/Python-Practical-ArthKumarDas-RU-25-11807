# Name: Arth Kumar Das
# Roll Number: RU-25-11807
# Unit: 3 - Object-Oriented Programming in Python
# Question: 3.2 - University Employee & Payroll System


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"{self.emp_id:<6}{self.name:<14}{self.department:<12}{'Employee':<10}"


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra_pct=20, da_pct=10, bonus=0):
        super().__init__(emp_id, name, department, base_salary)
        self.hra_pct = hra_pct
        self.da_pct = da_pct
        self.bonus = bonus

    def calculate_salary(self):
        hra = self.base_salary * self.hra_pct / 100
        da = self.base_salary * self.da_pct / 100
        return self.base_salary + hra + da + self.bonus

    def display_info(self):
        return f"{self.emp_id:<6}{self.name:<14}{self.department:<12}{'Full-Time':<10}"


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

    def display_info(self):
        return f"{self.emp_id:<6}{self.name:<14}{self.department:<12}{'Part-Time':<10}"


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_pct):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_pct = attendance_pct

    def calculate_salary(self):
        return self.base_salary * (self.attendance_pct / 100)

    def display_info(self):
        return f"{self.emp_id:<6}{self.name:<14}{self.department:<12}{'Intern':<10}"


def payroll_report(staff):
    print("\n" + "=" * 52)
    print(f"{'ID':<6}{'Name':<14}{'Dept':<12}{'Type':<10}{'Salary':>10}")
    print("-" * 52)
    total = 0
    for emp in staff:                      # polymorphism
        sal = emp.calculate_salary()
        total += sal
        print(f"{emp.display_info()}{sal:>10.2f}")
    print("-" * 52)
    print(f"{'TOTAL MONTHLY EXPENDITURE':<42}{total:>10.2f}")
    print("=" * 52)


def main():
    staff = [
        FullTimeEmployee("E101", "Dr. Sharma", "CSE", 80000, 20, 10, 5000),
        FullTimeEmployee("E102", "Prof. Mehta", "Maths", 65000, 20, 10, 3000),
        PartTimeEmployee("E201", "Ritu Singh", "Physics", 800, 60),
        PartTimeEmployee("E202", "Amit Verma", "CSE", 900, 45),
        Intern("I301", "Neha Das", "CSE", 10000, 90),
        Intern("I302", "Rahul Roy", "Admin", 8000, 75),
    ]
    payroll_report(staff)


if __name__ == "__main__":
    main()

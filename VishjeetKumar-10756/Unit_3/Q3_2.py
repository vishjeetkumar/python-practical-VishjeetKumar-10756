# Name: vishjeet kumar
# Roll Number: RU-25-10756
# Unit: 3 | Question: 3.2

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(f'{self.emp_id} | {self.name} | {self.department} | '
              f'{type(self).__name__} | Rs. {self.calculate_salary():.2f}')

class FullTimeEmployee(Employee):
    def calculate_salary(self):
        hra = self.base_salary * 0.20
        da = self.base_salary * 0.10
        bonus = 2000
        return self.base_salary + hra + da + bonus

class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours):
        super().__init__(emp_id, name, department, hourly_rate)
        self.hours = hours

    def calculate_salary(self):
        return self.base_salary * self.hours

class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance):
        super().__init__(emp_id, name, department, stipend)
        self.attendance = attendance

    def calculate_salary(self):
        return self.base_salary * self.attendance / 100

if __name__ == '__main__':
    employees = [FullTimeEmployee(101, 'Amit', 'IT', 30000),
                 PartTimeEmployee(102, 'Priya', 'HR', 500, 40),
                 Intern(103, 'Rahul', 'IT', 10000, 90)]
    print('MONTHLY PAYROLL REPORT')
    for e in employees:
        e.display_info()
    print(f'Total expenditure: Rs. {sum(e.calculate_salary() for e in employees):.2f}')

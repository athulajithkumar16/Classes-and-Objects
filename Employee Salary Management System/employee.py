class Employee():
    def __init__(self, name, emp_id):
        self.name = name
        self.emp_id = emp_id
    
    def display(self):
        print(f'Name : {self.name} \nEmp_id : {self.emp_id}')

class PermanentEmployee(Employee):
    def __init__(self, name, emp_id, basic_salary):
        super().__init__(name, emp_id)
        self.basic_salary = basic_salary

    def calculate_salary(self):
        return self.basic_salary + 0.1 * self.basic_salary
    
    def display(self):
        print(f'Name:{self.name} \nEmp_id:{self.emp_id} \nBasic Salary:{self.basic_salary} \nSalary:{self.calculate_salary()}')

class ContractEmployee(Employee):

    def __init__(self, name, emp_id, hours_worked, hourly_rate):
        super().__init__(name, emp_id)
        self.hours_worked = hours_worked
        self.hourly_rate = hourly_rate

    def calculate_salary(self):
        return self.hours_worked * self.hourly_rate

    def display(self):
        print(f'Name:{self.name} \nEmp_id:{self.emp_id} \nHours Worked:{self.hours_worked} \nHourly Rate:{self.hourly_rate} \nSalary:{self.calculate_salary()}')
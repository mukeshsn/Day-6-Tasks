class Employee:
    def __init__(self, name):
        self.name = name

    def calculate_salary(self):
        raise NotImplementedError

class FullTimeEmployee(Employee):
    def calculate_salary(self):
        return 50000

class ContractEmployee(Employee):
    def calculate_salary(self):
        return 30000

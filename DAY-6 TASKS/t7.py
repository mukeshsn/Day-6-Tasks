class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.__salary = salary

    def update_salary(self, new_salary):
        if new_salary > 0:
            self.__salary = new_salary

    def get_salary(self):
        return self.__salary

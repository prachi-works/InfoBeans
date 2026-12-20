class Employee:
    def __init__(self, employee_id, name, salary):
        self.employee_id = employee_id
        self.name = name
        self.salary = salary

    def display(self):
        print(self.employee_id, self.name, self.salary)


class Department:
    def __init__(self, department_name):
        self.department_name = department_name
        self.employees = []

    def add_employee(self, employee):
        self.employees.append(employee)

    def display_employees(self):
        print("Department:", self.department_name)
        for employee in self.employees:
            employee.display()

    def total_salary(self):
        total = 0
        for employee in self.employees:
            total += employee.salary
        return total


if __name__ == "__main__":
    it = Department("IT")
    it.add_employee(Employee(1, "Rahul", 40000))
    it.add_employee(Employee(2, "Priya", 45000))
    it.display_employees()
    print("Department salary:", it.total_salary())

class Employee:
    total_employees = 0

    def __init__(self, employee_id, name, department, salary):
        self.employee_id = employee_id
        self.name = name
        self.department = department
        self.salary = salary
        Employee.total_employees += 1

    def display_details(self):
        print("Employee ID:", self.employee_id)
        print("Name:", self.name)
        print("Department:", self.department)
        print("Salary:", self.salary)

    def increase_salary(self, percentage):
        if percentage < 0:
            raise ValueError("Percentage cannot be negative")
        self.salary += self.salary * percentage / 100

    @classmethod
    def from_string(cls, data):
        employee_id, name, department, salary = data.split("-")
        return cls(int(employee_id), name, department, float(salary))


if __name__ == "__main__":
    employee1 = Employee.from_string("101-Rahul-IT-50000")
    employee2 = Employee(102, "Priya", "HR", 45000)
    employee1.display_details()
    employee1.increase_salary(10)
    print("After increment:", employee1.salary)
    print("Total employees:", Employee.total_employees)

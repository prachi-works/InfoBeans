# 25. Employee Work Report System
# Problem Statement

# Different employees submit reports differently.

# Create:

# abstract class WorkReport

# Child:

# DeveloperReport
# TesterReport
# ManagerReport
from abc import ABC, abstractmethod

class WorkReport(ABC):

    def __init__(self, employee_name):
        self.employee_name = employee_name

    @abstractmethod
    def submit_report(self):
        pass


class DeveloperReport(WorkReport):

    def __init__(self, employee_name, tasks_completed, bugs_fixed):
        super().__init__(employee_name)
        self.tasks_completed = tasks_completed
        self.bugs_fixed = bugs_fixed

    def submit_report(self):
        print("Developer Report")
        print("Employee:", self.employee_name)
        print("Tasks Completed:", self.tasks_completed)
        print("Bugs Fixed:", self.bugs_fixed)


class TesterReport(WorkReport):

    def __init__(self, employee_name, test_cases, bugs_found):
        super().__init__(employee_name)
        self.test_cases = test_cases
        self.bugs_found = bugs_found

    def submit_report(self):
        print("Tester Report")
        print("Employee:", self.employee_name)
        print("Test Cases Executed:", self.test_cases)
        print("Bugs Found:", self.bugs_found)


class ManagerReport(WorkReport):

    def __init__(self, employee_name, meetings, projects_managed):
        super().__init__(employee_name)
        self.meetings = meetings
        self.projects_managed = projects_managed

    def submit_report(self):
        print("Manager Report")
        print("Employee:", self.employee_name)
        print("Meetings Conducted:", self.meetings)
        print("Projects Managed:", self.projects_managed)


# Creating objects

d1 = DeveloperReport("Rahul", 5, 3)
t1 = TesterReport("Amit", 20, 4)
m1 = ManagerReport("Priya", 6, 2)

d1.submit_report()

print()

t1.submit_report()

print()

m1.submit_report()
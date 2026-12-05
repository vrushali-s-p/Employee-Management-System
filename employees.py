# Employee Management System
# Version 3

employees = [
    {
        "id": 101,
        "name": "Rahul",
        "department": "IT",
        "salary": 5000
    },
    {
        "id": 102,
        "name": "Priya",
        "department": "HR",
        "salary": 4500
    },
    {
        "id": 103,
        "name": "Amit",
        "department": "Finance",
        "salary": 5500
    }
]


def display_employees():

    print("Employee Management System - V3")

    for employee in employees:

        print("--------------------")

        print("ID:", employee["id"])
        print("Name:", employee["name"])
        print("Department:", employee["department"])
        print("Salary:", employee["salary"])


display_employees()
# Employee Search Feature

def search_employee(employee_id):

    for employee in employees:

        if employee["id"] == employee_id:

            print("Employee Found!")
            print("Name:", employee["name"])
            print("Department:", employee["department"])

            return

    print("Employee Not Found")


search_employee(102)
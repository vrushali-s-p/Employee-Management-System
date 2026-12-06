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


# Employee Salary Update Feature

def update_employee_salary(employee_id, new_salary):

    for employee in employees:

        if employee["id"] == employee_id:

            employee["salary"] = new_salary

            print("Salary updated successfully!")
            print("Employee Name:", employee["name"])
            print("New Salary:", employee["salary"])

            return

    print("Employee Not Found!")


# Test salary update
update_employee_salary(102, 6000)

# Display updated employee details
display_employees()


# Employee Deletion Feature

def delete_employee(employee_id):

    for employee in employees:

        if employee["id"] == employee_id:

            employees.remove(employee)

            print("Employee deleted successfully!")
            print("Deleted Employee:", employee["name"])

            return

    print("Employee Not Found!")


# Test employee deletion
delete_employee(103)

# Display remaining employees
display_employees()

def add_employee(employee_id, name, department, salary):
    for employee in employees:
        if employee["id"] == employee_id:
            print("Employee ID already exists!")
            return

    new_employee = {
        "id": employee_id,
        "name": name,
        "department": department,
        "salary": salary
    }

    employees.append(new_employee)

    print("Employee added successfully!")
    print("Name:", name)


add_employee(104, "Sneha", "IT", 6500)

display_employees()
print("Employee Management System - Developer 2 Final Version")
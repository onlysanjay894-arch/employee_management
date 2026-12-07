employees = []

def add_employee(name, salary):
    employee = {
        "name": name,
        "salary": salary
    }

    employees.append(employee)
    print("Employee added successfully")

def show_employees():
    for employee in employees:
        print(employee)

add_employee("Sanjay", 25000)
add_employee("Rahul", 30000)

show_employees()
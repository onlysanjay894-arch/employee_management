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

add_employee("Sanjay", 26000)
add_employee("Rahul", 40000)

show_employees()
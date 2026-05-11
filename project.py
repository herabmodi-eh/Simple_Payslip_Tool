import pickle

class Employee:
    def __init__(self, emp_id, name, salary):
        self.emp_id = emp_id
        self.name = name
        self.salary = salary
        self.payslip = 0.0

    def update_payslip(self, payslip_amount):
        self.payslip = payslip_amount

    def __str__(self):
        return f"Employee ID: {self.emp_id} \t Name: {self.name} \t Salary: {self.salary} \t Payslip: {self.payslip}"

def register_employee(employees):
    emp_id = input("Enter Employee ID: ")
    name = input("Enter Employee Name: ")
    salary = float(input("Enter Employee Salary: "))
    employees.append(Employee(emp_id, name, salary))
    save_employee_data(employees)
    print("Employee registered successfully!")

def generate_payslip(employees):
    emp_id = input("Enter Employee ID: ")
    payslip_amount = float(input("Enter Payslip Amount: "))
    for emp in employees:
        if emp.emp_id == emp_id:
            emp.update_payslip(payslip_amount)
            save_employee_data(employees)
            print("Payslip generated successfully!")
            return
    print("Employee not found!")

def list_employees(employees):
    for emp in employees:
        print(emp)

def update_payslip(employees):
    emp_id = input("Enter Employee ID: ")
    updated_payslip = float(input("Enter Updated Payslip Amount: "))
    for emp in employees:
        if emp.emp_id == emp_id:
            emp.update_payslip(updated_payslip)
            save_employee_data(employees)
            print("Payslip updated successfully!")
            return
    print("Employee not found!")

def save_employee_data(employees):
    with open("all_data.pkl", "wb") as file:
        pickle.dump(employees, file)

def load_employee_data():
    try:
        with open("all_data.pkl", "rb") as file:
            employees = pickle.load(file)
        return employees
    except FileNotFoundError:
        return []

def main():
    employees = load_employee_data()

    while True:
        print("Payslip Menu")
        print("1. Registered Employee")
        print("2. Generate Payslip")
        print("3. List of Employee")
        print("4. Update Payslip")
        print("0. Exit")
        choice = input("Enter your Choice: ")

        if choice == "1":
            register_employee(employees)
        elif choice == "2":
            generate_payslip(employees)
        elif choice == "3":
            list_employees(employees)
        elif choice == "4":
            update_payslip(employees)
        elif choice == "0":
            save_employee_data(employees)
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
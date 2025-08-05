from db import (get_conn, init_db, add_employee, list_employees,
                update_employee, delete_employee, search_employees)
from auth import register, login
import sys

MENU = """
===== Employee Management =====
1) Display employees
2) Add a new employee
3) Update an existing employee
4) Delete an employee
5) Search employees
0) Logout
"""

def display_employees(rows):
    if not rows:
        print("No employees found.")
        return
    print("ID | Name                 | Department        | Salary     | Hire Date")
    print("---+----------------------+-------------------+------------+------------")
    for employee in rows:
        emp_id = employee['emp_id']
        name = employee['name'][:18]
        department = employee['department'] if employee['department'] else ''
        salary = employee['salary'] if employee['salary'] else ''
        hire_date = employee['hire_date'] if employee['hire_date'] else ''
        print(f"{emp_id:<2} | {name:<18} | {department:<17} | {salary:<10} | {hire_date}")

def main():
    conn = get_conn()
    init_db(conn)

    while True:
        print("\n===== Main Menu =====")
        print("1) Register")
        print("2) Login")
        print("3) Exit")
        main_choice = input("Select [1-3]: ").strip()

        if main_choice == '1':
            user_id = register()
            if user_id:
                print("Registration successful. Please login next.")
        elif main_choice == '2':
            user_id = login()
            if user_id:
                while True:
                    print(MENU)
                    choice = input("Select [0-5]: ").strip()
                    if choice == '1':
                        display_employees(list_employees(conn, user_id))
                    elif choice == '2':
                        full_name = input("Full Name (First Last): ").strip()
                        dept = input("Department: ").strip() or None
                        sal = input("Salary (e.g. 50000.00): ").strip()
                        salary = float(sal) if sal else None
                        add_employee(conn, user_id, full_name, dept, salary)
                        print("Added successfully.")
                    elif choice == '3':
                        eid = int(input("Employee ID to update: ").strip())
                        new_name = input("New Full Name: ").strip() or None
                        new_dept = input("New department: ").strip() or None
                        new_sal = input("New salary: ").strip()
                        new_salary = float(new_sal) if new_sal else None
                        update_employee(conn, user_id, eid, new_name, new_dept, new_salary)
                        print("Updated successfully.")
                    elif choice == '4':
                        eid = int(input("Employee ID to delete: ").strip())
                        if delete_employee(conn, user_id, eid):
                            print("Deleted successfully.")
                        else:
                            print("No such employee found.")
                    elif choice == '5':
                        search_value = input("Search (name or department): ").strip()
                        display_employees(search_employees(conn, user_id, search_value))
                    elif choice == '0':
                        print("Logging out.")
                        break
                    else:
                        print("Invalid menu choice.")
        elif main_choice == '3':
            print("Exiting...")
            conn.close()
            sys.exit(0)
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()

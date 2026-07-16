import employee
import student

import analytics
import department_analysis

import csv_export
import student_csv_export



def employee_menu():


    while True:


        print("""
========== Employee Management ==========
1. Add Employee
2. View Employee
3. Update Employee
4. Delete Employee
5. Export CSV
6. Back
""")


        choice = int(
            input("Enter choice: ")
        )


        match choice:


            case 1:
                employee.add_employee()


            case 2:
                employee.view_employee()


            case 3:
                employee.update_employee()


            case 4:
                employee.delete_employee()


            case 5:
                csv_export.csv_convert()


            case 6:
                break



def student_menu():


    while True:


        print("""
========== Student Management ==========
1. Add Student
2. View Student
3. Update Student
4. Delete Student
5. Export CSV
6. Back
""")


        choice = int(
            input("Enter choice: ")
        )



        match choice:


            case 1:
                student.add_student()


            case 2:
                student.view_student()


            case 3:
                student.update_student()


            case 4:
                student.delete_student()


            case 5:
                student_csv_export.csv_convert()


            case 6:
                break




def main():


    while True:


        print("""
========== Main Menu ==========

1. Employee Management
2. Student Management
3. Financial Analytics
4. Department Capacity Analysis
5. Exit

""")


        choice = int(
            input("Enter choice: ")
        )



        match choice:


            case 1:

                employee_menu()



            case 2:

                student_menu()



            case 3:

                analytics.plot_department_data()



            case 4:

                department_analysis.analyze_department()



            case 5:

                print(
                    "Thank you!"
                )

                break



            case _:

                print(
                    "Invalid choice"
                )




if __name__ == "__main__":

    main()
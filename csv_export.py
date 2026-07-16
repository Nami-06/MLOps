import csv
import employee



def csv_convert():

    employees = employee.view_employee()


    if employees is None:

        print("No employee data.")

        return



    if len(employees) == 0:

        print("No employees found.")

        return




    with open(
            "employees.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as csvfile:


        writer = csv.writer(csvfile)



        writer.writerow(
            [
                "Employee ID",
                "Employee Name",
                "Salary",
                "Department",
                "Mentor Capacity"
            ]
        )



        for emp in employees:


            writer.writerow(
                [
                    emp[0],
                    emp[1],
                    emp[2],
                    emp[3],
                    emp[4]
                ]
            )



    print(
        "Employee data exported successfully."
    )




if __name__ == "__main__":

    csv_convert()
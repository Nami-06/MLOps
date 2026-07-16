from sql import execute



def add_employee():

    emp_id = int(input("Enter Employee ID: "))
    name = input("Enter Employee Name: ")
    salary = float(input("Enter Salary: "))

    department = input(
        "Enter Department (CSE/ECE/EEE): "
    ).upper()

    mentor_capacity = int(
        input("Enter Mentor Capacity: ")
    )


    query = f"""
    INSERT INTO employee
    (
        employee_id,
        employee_name,
        salary,
        department,
        mentor_capacity
    )

    VALUES
    (
        {emp_id},
        '{name}',
        {salary},
        '{department}',
        {mentor_capacity}
    );
    """


    rows = execute(query)


    if rows is not None:

        print(
            "Employee record added successfully."
        )




def view_employee():

    query = """
    SELECT * FROM employee;
    """


    employees = execute(query)


    if employees:


        print("\n========== Employee Records ==========")


        for emp in employees:


            print(
                f"Employee ID      : {emp[0]}"
            )

            print(
                f"Employee Name    : {emp[1]}"
            )

            print(
                f"Salary           : {emp[2]}"
            )

            print(
                f"Department       : {emp[3]}"
            )

            print(
                f"Mentor Capacity  : {emp[4]}"
            )


            print("-"*40)



    else:

        print(
            "No employee records found."
        )


    return employees





def update_employee():


    emp_id = int(
        input("Enter Employee ID to update: ")
    )


    name = input(
        "Enter New Employee Name: "
    )


    salary = float(
        input("Enter New Salary: ")
    )


    department = input(
        "Enter New Department (CSE/ECE/EEE): "
    ).upper()


    mentor_capacity = int(
        input("Enter New Mentor Capacity: ")
    )



    query = f"""

    UPDATE employee

    SET

    employee_name = '{name}',

    salary = {salary},

    department = '{department}',

    mentor_capacity = {mentor_capacity}


    WHERE employee_id = {emp_id};

    """



    rows = execute(query)



    if rows > 0:

        print(
            "Employee updated successfully."
        )

    else:

        print(
            "Employee not found."
        )





def delete_employee():


    emp_id = int(
        input("Enter Employee ID to delete: ")
    )


    query = f"""

    DELETE FROM employee

    WHERE employee_id = {emp_id};

    """



    rows = execute(query)



    if rows > 0:

        print(
            "Employee deleted successfully."
        )

    else:

        print(
            "Employee not found."
        )
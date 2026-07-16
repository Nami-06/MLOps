from student_sql import execute




def add_student():


    student_id = int(
        input("Enter Student ID: ")
    )


    name = input(
        "Enter Student Name: "
    )


    marks = float(
        input("Enter Marks: ")
    )


    fees = float(
        input("Enter Course Fee: ")
    )


    department = input(
        "Enter Department (CSE/ECE/EEE): "
    ).upper()



    query = f"""

    INSERT INTO student

    (
        student_id,
        student_name,
        marks,
        fees,
        department
    )


    VALUES

    (
        {student_id},
        '{name}',
        {marks},
        {fees},
        '{department}'
    );

    """



    rows = execute(query)



    if rows is not None:

        print(
            "Student record added successfully."
        )





def view_student():


    query = """

    SELECT * FROM student;

    """



    students = execute(query)



    if students:


        print("\n========== Student Records ==========")



        for stu in students:


            print(
                f"Student ID   : {stu[0]}"
            )


            print(
                f"Student Name : {stu[1]}"
            )


            print(
                f"Marks        : {stu[2]}"
            )


            print(
                f"Fees         : {stu[3]}"
            )


            print(
                f"Department   : {stu[4]}"
            )


            print("-"*40)



    else:


        print(
            "No student records found."
        )


    return students





def update_student():


    student_id = int(
        input("Enter Student ID to update: ")
    )


    name = input(
        "Enter New Student Name: "
    )


    marks = float(
        input("Enter New Marks: ")
    )


    fees = float(
        input("Enter New Fees: ")
    )


    department = input(
        "Enter New Department (CSE/ECE/EEE): "
    ).upper()



    query = f"""

    UPDATE student

    SET

    student_name = '{name}',

    marks = {marks},

    fees = {fees},

    department = '{department}'


    WHERE student_id = {student_id};


    """



    rows = execute(query)



    if rows > 0:

        print(
            "Student updated successfully."
        )


    else:

        print(
            "Student not found."
        )





def delete_student():


    student_id = int(
        input("Enter Student ID to delete: ")
    )


    query = f"""

    DELETE FROM student

    WHERE student_id = {student_id};

    """



    rows = execute(query)



    if rows > 0:

        print(
            "Student deleted successfully."
        )


    else:

        print(
            "Student not found."
        )
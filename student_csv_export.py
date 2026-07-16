import csv
import student




def csv_convert():


    students = student.view_student()



    if students is None:

        print("No student data.")

        return



    if len(students) == 0:

        print("No students found.")

        return





    with open(
            "students.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as csvfile:



        writer = csv.writer(csvfile)



        writer.writerow(
            [
                "Student ID",
                "Student Name",
                "Marks",
                "Course Fee",
                "Department"
            ]
        )



        for stu in students:


            writer.writerow(
                [
                    stu[0],
                    stu[1],
                    stu[2],
                    stu[3],
                    stu[4]
                ]
            )



    print(
        "Student data exported successfully."
    )




if __name__ == "__main__":

    csv_convert()
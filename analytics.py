import sqlite3
import matplotlib.pyplot as plt


def get_revenue_expense_data():

    departments = [
        "CSE",
        "ECE",
        "EEE"
    ]

    total_salary = []

    total_fees = []


    emp_db = sqlite3.connect(
        "employee.db"
    )

    stu_db = sqlite3.connect(
        "student.db"
    )


    emp_cursor = emp_db.cursor()

    stu_cursor = stu_db.cursor()



    for dept in departments:


        # Expense (Employee Salary)

        emp_cursor.execute(
            """
            SELECT SUM(salary)

            FROM employee

            WHERE department=?
            """,
            (dept,)
        )


        salary = emp_cursor.fetchone()[0]


        if salary is None:

            salary = 0


        total_salary.append(
            salary
        )



        # Revenue (Student Fees)

        stu_cursor.execute(
            """
            SELECT SUM(fees)

            FROM student

            WHERE department=?
            """,
            (dept,)
        )


        fees = stu_cursor.fetchone()[0]


        if fees is None:

            fees = 0


        total_fees.append(
            fees
        )



    emp_db.close()

    stu_db.close()



    return departments, total_fees, total_salary





def plot_revenue_vs_expense():


    departments, revenue, expense = get_revenue_expense_data()


    x = range(
        len(departments)
    )


    width = 0.35



    plt.figure(
        figsize=(9,6)
    )



    # Revenue bars

    plt.bar(
        [
            i-width/2
            for i in x
        ],
        revenue,
        width,
        color="green",
        label="Total Fees (Revenue)"
    )



    # Expense bars

    plt.bar(
        [
            i+width/2
            for i in x
        ],
        expense,
        width,
        color="red",
        label="Total Salary (Expense)"
    )



    plt.xticks(
        x,
        departments
    )


    plt.xlabel(
        "Department"
    )


    plt.ylabel(
        "Amount"
    )


    plt.title(
        "Department Revenue vs Expense"
    )


    plt.legend()


    plt.grid(
        axis="y",
        linestyle="--"
    )


    plt.show()





if __name__ == "__main__":

    plot_revenue_vs_expense()
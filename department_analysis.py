import sqlite3
import matplotlib.pyplot as plt
import numpy as np
import math
from sklearn.linear_model import LinearRegression

MAX_UTILIZATION = 80
def get_data():

    departments = ["CSE", "ECE", "EEE"]
    emp_db = sqlite3.connect("employee.db")
    stu_db = sqlite3.connect("student.db")

    ec = emp_db.cursor()
    sc = stu_db.cursor()

    data = []
    for dept in departments:
        ec.execute(
            "SELECT COUNT(*),SUM(salary),SUM(mentor_capacity) "
            "FROM employee WHERE department=?",
            (dept,)
        )
        e = ec.fetchone()
        sc.execute(
            "SELECT COUNT(*),SUM(fees) "
            "FROM student WHERE department=?",
            (dept,)
        )

        s = sc.fetchone()

        employees = e[0]
        salary = e[1] or 0
        capacity = e[2] or 0

        students = s[0]
        fees = s[1] or 0

        profit = fees - salary

        utilization = (
            students / capacity * 100
            if capacity else 0
        )

        spm = (
            students / employees
            if employees else 0
        )

        if utilization > MAX_UTILIZATION:

            shortage = students - capacity

            extra = math.ceil(
                shortage /
                (capacity / employees)
            )

            suggestion = f"Add {extra} employee(s)"
        else:
            suggestion = "No requirement"
        data.append({
            "dept": dept,
            "employees": employees,
            "students": students,
            "salary": salary,
            "fees": fees,
            "profit": profit,
            "capacity": capacity,
            "utilization": utilization,
            "spm": spm,
            "suggestion": suggestion
        })

    emp_db.close()
    stu_db.close()
    return data
def display_analysis(data):

    print("\n========== Department Capacity Analysis ==========")
    print(
        f"{'Dept':<8}"
        f"{'Emp':<8}"
        f"{'Students':<10}"
        f"{'Capacity':<12}"
        f"{'Util %':<10}"
        f"{'Profit/Loss':<15}"
    )

    print("-"*75)

    for d in data:

        print(
            f"{d['dept']:<8}"
            f"{d['employees']:<8}"
            f"{d['students']:<10}"
            f"{d['capacity']:<12}"
            f"{d['utilization']:.2f}%{'':<4}"
            f"{d['profit']:<15}"
        )

        print(
            "Students per Mentor:",
            round(d["spm"],2)
        )

        print(
            "Suggestion:",
            d["suggestion"]
        )

        print("-"*75)

def regression_model(data):

    x = np.arange(
        len(data)
    ).reshape(-1,1)


    y = np.array(
        [d["profit"] for d in data]
    )

    model = LinearRegression()

    model.fit(
        x,
        y
    )

    prediction = model.predict(x)

    return x,y,prediction,model

def prediction_table(data):

    x,y,prediction,model = regression_model(data)

    print("\n========== Profit/Loss Prediction ==========")

    print(
        f"{'Dept':<10}"
        f"{'Actual':<15}"
        f"{'Predicted':<15}"
    )

    print("-"*40)

    for i,d in enumerate(data):

        print(
            f"{d['dept']:<10}"
            f"{y[i]:<15.2f}"
            f"{prediction[i]:<15.2f}"
        )
    print("-"*40)

def revenue_expense(data):

    dept = [d["dept"] for d in data]
    fees = [d["fees"] for d in data]
    salary = [d["salary"] for d in data]
    x = np.arange(len(dept))

    plt.figure(figsize=(8,5))

    plt.bar(
        x-0.2,
        fees,
        0.4,
        label="Revenue",
        color="green"
    )
    plt.bar(
        x+0.2,
        salary,
        0.4,
        label="Expense",
        color="red"
    )
    plt.xticks(
        x,
        dept
    )
    plt.title(
        "Revenue vs Expense"
    )
    plt.legend()
    plt.grid(
        axis="y"
    )
    plt.show()

def profit_loss_graph(data):

    dept = [d["dept"] for d in data]

    profit = [d["profit"] for d in data]

    plt.figure(figsize=(8,5))

    plt.bar(
        dept,
        profit,
        color="green"
    )
    plt.title(
        "Department Wise Profit/Loss"
    )
    plt.ylabel(
        "Profit/Loss"
    )

    plt.grid(
        axis="y"
    )

    plt.show()

def capacity_graph(data):

    dept = [d["dept"] for d in data]

    utilization = [
        d["utilization"]
        for d in data
    ]

    plt.figure(figsize=(8,5))

    plt.bar(
        dept,
        utilization,
        color=[
            "red",
            "blue",
            "yellow"
        ]
    )

    plt.axhline(
        80,
        color="green",
        linestyle="--",
        label="Limit"
    )

    plt.title(
        "Capacity Utilization"
    )
    plt.ylabel(
        "%"
    )
    plt.legend()
    plt.grid(
        axis="y"
    )
    plt.show()

def regression_graph(data):

    x,y,prediction,model = regression_model(data)

    dept = [
        d["dept"]
        for d in data
    ]
    plt.figure(figsize=(8,5))
    plt.scatter(
        x,
        y,
        label="Actual"
    )

    plt.plot(
        x,
        prediction,
        color="red",
        marker="o",
        label="Prediction"
    )

    plt.xticks(
        x.flatten(),
        dept
    )

    plt.title(
        "Profit/Loss Linear Regression"
    )

    plt.legend()
    plt.grid()
    plt.show()

def main():

    data = get_data()
    display_analysis(data)
    prediction_table(data)
    revenue_expense(data)
    profit_loss_graph(data)
    capacity_graph(data)
    regression_graph(data)

if __name__ == "__main__":
    main()
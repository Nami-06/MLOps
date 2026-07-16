import sqlite3


def get_connection():

    try:

        connection = sqlite3.connect("employee.db")

        cursor = connection.cursor()


        create_table_query = """
        CREATE TABLE IF NOT EXISTS employee(

            employee_id INTEGER PRIMARY KEY,
            employee_name TEXT NOT NULL,
            salary REAL,
            department TEXT,
            mentor_capacity INTEGER

        );
        """


        cursor.execute(create_table_query)

        connection.commit()

        cursor.close()


        return connection


    except Exception as e:

        print("Database Connection Failed")
        print(e)

        return None
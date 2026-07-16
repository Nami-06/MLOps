import sqlite3


def get_connection():

    try:

        connection = sqlite3.connect("student.db")

        cursor = connection.cursor()


        create_table_query = """
        CREATE TABLE IF NOT EXISTS student(

            student_id INTEGER PRIMARY KEY,
            student_name TEXT NOT NULL,
            marks REAL,
            fees REAL,
            department TEXT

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
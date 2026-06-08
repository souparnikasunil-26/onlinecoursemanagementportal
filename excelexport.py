import pandas as pd
import sqlite3

# rest of code...
def export_courses():

    conn = sqlite3.connect("database/portal.db")

    df = pd.read_sql_query(
        "SELECT * FROM courses",
        conn
    )

    df.to_excel(
        "course_report.xlsx",
        index=False
    )

    conn.close()
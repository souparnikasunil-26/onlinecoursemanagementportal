def get_courses():

    conn = sqlite3.connect("database/portal.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM courses")

    data = cursor.fetchall()

    conn.close()

    return data
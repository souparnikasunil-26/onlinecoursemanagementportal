def get_statistics():

    conn = sqlite3.connect("database/portal.db")
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM users")
    students = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM courses")
    courses = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM enrollments")
    enrollments = cursor.fetchone()[0]

    conn.close()

    return students,courses,enrollments
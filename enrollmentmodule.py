from datetime import datetime

def enroll_course(student_id,course_id):

    conn = sqlite3.connect("database/portal.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO enrollments(
    student_id,
    course_id,
    enrollment_date,
    status)
    VALUES(?,?,?,?)
    """,(student_id,
         course_id,
         datetime.now().strftime("%Y-%m-%d"),
         "In Progress"))

    conn.commit()
    conn.close()
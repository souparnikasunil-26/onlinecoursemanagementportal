def mark_completed(enrollment_id):

    conn = sqlite3.connect("database/portal.db")
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE enrollments
    SET status='Completed'
    WHERE enrollment_id=?
    """,(enrollment_id,))

    conn.commit()
    conn.close()
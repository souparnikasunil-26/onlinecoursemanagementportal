def add_course(name, description,
               category, duration,
               instructor):

    conn = sqlite3.connect("database/portal.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO courses(
    course_name,
    description,
    category,
    duration,
    instructor_name)
    VALUES(?,?,?,?,?)
    """,(name,description,
         category,duration,
         instructor))

    conn.commit()
    conn.close()
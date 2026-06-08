def register_user(name, email, password, role):
    conn = sqlite3.connect("database/portal.db")
    cursor = conn.cursor()

    password = encrypt_password(password)

    cursor.execute("""
    INSERT INTO users(name,email,password,role)
    VALUES(?,?,?,?)
    """,(name,email,password,role))

    conn.commit()
    conn.close()
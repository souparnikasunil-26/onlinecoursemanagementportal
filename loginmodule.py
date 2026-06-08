def login_user(email,password):

    conn = sqlite3.connect("database/portal.db")
    cursor = conn.cursor()

    password = encrypt_password(password)

    cursor.execute("""
    SELECT * FROM users
    WHERE email=? AND password=?
    """,(email,password))

    user = cursor.fetchone()

    conn.close()

    return user
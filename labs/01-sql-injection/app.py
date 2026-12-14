import sqlite3

def auth(user,password):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    query = f"SELECT * FROM users WHERE username = '{user}' AND password = '{password}'"

    cursor.execute(query)
    result = cursor.fetchone()
    conn.close()

    if result:
        return "Access permitted"
    else:
        return "Access denied"
import sqlite3
from contextlib import closing


def auth(user, password):
    with closing(sqlite3.connect("database.db")) as conn:
        result = conn.execute(
            "SELECT 1 FROM users WHERE username = ? AND password = ? LIMIT 1",
            (user, password),
        ).fetchone()

    return "Access permitted" if result else "Access denied"
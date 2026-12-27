
from database import get_connection
import sqlite3

connection = sqlite3.connect(get_connection)


with get_connection() as connection:
    users = connection.execute("SELECT id, username, password_hash FROM users" ).fetchall()

for user in users:
    print(user)

connection.close()
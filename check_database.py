
from database import DATABASE_PATH
import sqlite3

connection = sqlite3.connect(DATABASE_PATH)


users = connection.execute("SELECT id, username, password_hash FROM users" ).fetchall()

for user in users:
    print(user)

connection.close()
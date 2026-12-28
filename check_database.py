
from database import get_connection

with get_connection() as connection:
    users = connection.execute("SELECT id, username FROM users" ).fetchall()

for user in users:
    print(user)

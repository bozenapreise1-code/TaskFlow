import sqlite3
from pathlib import Path

#Always place the database in the main project folder
BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "todo.db"

def create_tables():
    connection = sqlite3.connect(DATABASE_PATH)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY ,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL 
            )
    """)
    connection.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY ,
            user_id INTEGER NOT NULL,
            task TEXT NOT NULL,
            completed INTEGER  NOT NULL DEFAULT 0,
            FOREIGN KEY (user_id) REFERENCES users (id)
            )
    """)

    connection.commit()
    connection.close()

if __name__ == '__main__':
    create_tables()
    print("Database tables created successfully!")
    print("Database location: ", (DATABASE_PATH))

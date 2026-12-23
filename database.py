import sqlite3
from pathlib import Path

#Always place the database in the main project folder
BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "todo.db"

def create_tables():

    with sqlite3.connect(DATABASE_PATH) as connection:

        #Create users table
        connection.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY,
                username TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL
            )
        """)

        #Create task table
        connection.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY,
                user_id INTEGER NOT NULL,
                task TEXT NOT NULL,
                completed INTEGER NOT NULL DEFAULT 0,
                priority TEXT NOT NULL DEFAULT 'Medium',
                    CHECK (priority IN ('Low', 'Medium', 'High')),
                FOREIGN KEY (user_id) REFERENCES users (id)
                )
            """)
        #Check wether the priority column already exists
        columns = connection.execute(
            "PRAGMA table_info(tasks)"
        ).fetchall()

        column_names = [column[1] for column in columns]

        if "priority" not in column_names:
            connection.execute(""" 
                ALTER TABLE tasks
                ADD COLUMN priority TEXT NOT NULL DEFAULT 'Medium'
                CHECK (priority IN ('Low', 'Medium', 'High'))
            """)

if __name__ =='__main__':
    create_tables()
    print("Database tables created successfully!")
    print("Database location:", DATABASE_PATH)
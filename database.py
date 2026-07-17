import sqlite3

DATABASE = "task_manager.db"

def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()

    # Create Users table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT NOT NULL
        )
    """)

    # Create Tasks table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            status TEXT NOT NULL,
            user_id INTEGER,
            FOREIGN KEY (user_id) REFERENCES Users(id)
        )
    """)
    
    cursor.execute("""
    INSERT OR IGNORE INTO Users (id, username, password, role)
    VALUES
    (1, 'admin', 'admin123', 'Admin'),
    (2, 'alice', 'alice123', 'User')
    """)

    cursor.execute("""
    INSERT OR IGNORE INTO Tasks (id, title, status, user_id)
    VALUES
    (1, 'Learn Flask', 'Pending', 2),
    (2, 'Build API', 'Completed', 2)
    """)

    conn.commit()
    conn.close()
import sqlite3
import os
from pathlib import Path

# Define the path where the database will be created
PROJECT_ROOT = Path(__file__).parent.parent
DB_PATH = PROJECT_ROOT / "data" / "db" / "FileStorage.db"

def create_database(db_path=DB_PATH):
    """
    Creates the SQLite database and the file_records table.
    """
    try:
        # Connect to SQLite (this will create the DB file if it doesn't exist)
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Create the table with the specified columns
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS file_records (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                path TEXT NOT NULL,
                description TEXT,
                source TEXT,
                metadata TEXT
            )
        ''')
        
        conn.commit()
        print(f"Database created successfully at {db_path} with table 'file_records'.")
        
    except sqlite3.Error as e:
        print(f"Error creating database: {e}")
    finally:
        if conn:
            conn.close()

if __name__ == "__main__":
    create_database()

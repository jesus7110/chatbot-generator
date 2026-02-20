import sqlite3
import json
import ast
from pathlib import Path

# Path to the database
PROJECT_ROOT = Path(__file__).parent.parent
DB_PATH = PROJECT_ROOT / "data" / "db" / "FileStorage.db"

def insert_dummy_data(db_path=DB_PATH):
    """
    Inserts 4 dummy records into the file_records table.
    """
    if not db_path.exists():
        print(f"Database not found at {db_path}. Please run create_db.py first.")
        return

    dummy_data = [
        (
            "Quarterly_Report_Q1.pdf", 
            "/storage/reports/Quarterly_Report_Q1.pdf", 
            "Financial report for the first quarter.", 
            "Finance Department", 
            json.dumps({"author": "Alice", "pages": 15, "tags": ["finance", "report", "q1"]})
        ),
        (
            "Employee_Handbook_2026.docx", 
            "/storage/hr/Employee_Handbook_2026.docx", 
            "Updated employee handbook policies.", 
            "HR System", 
            json.dumps({"version": "2.1", "author": "Bob", "tags": ["hr", "policy", "handbook"]})
        ),
        (
            "Backend_Architecture.png", 
            "/storage/tech/diagrams/Backend_Architecture.png", 
            "System architecture diagram for the new microservices.", 
            "Tech Team", 
            json.dumps({"resolution": "1920x1080", "author": "Charlie", "tags": ["architecture", "diagram"]})
        ),
        (
            "user_feedback_export.csv", 
            "/storage/support/user_feedback_export.csv", 
            "Raw CSV export of user feedback from last month.", 
            "Customer Support DB", 
            json.dumps({"rows": 2450, "generated_by": "System", "tags": ["feedback", "csv", "data"]})
        )
    ]

    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # Insert multiple records
        cursor.executemany('''
            INSERT INTO file_records (name, path, description, source, metadata)
            VALUES (?, ?, ?, ?, ?)
        ''', dummy_data)

        conn.commit()
        print(f"Successfully inserted {cursor.rowcount} dummy records into {db_path}")

        # Verify insertion
        print("\n--- Verifying Data Insertion ---")
        cursor.execute("SELECT * FROM file_records")
        rows = cursor.fetchall()
        
        for row in rows:
            print(f"ID: {row[0]}")
            print(f"  Name: {row[1]}")
            print(f"  Path: {row[2]}")
            print(f"  Desc: {row[3]}")
            print(f"  Source: {row[4]}")
            print(f"  MetaData: {row[5]}\n")
            
    except sqlite3.Error as e:
        print(f"Database error occurred: {e}")
    finally:
        if conn:
            conn.close()

if __name__ == "__main__":
    insert_dummy_data()

import sqlite3
from pathlib import Path
from typing import List, Dict, Optional, Any

# Assuming the FileStorage.db is in the data/db directory relative to the project root
PROJECT_ROOT = Path(__file__).parent.parent.parent
DB_PATH = PROJECT_ROOT / "data" / "db" / "FileStorage.db"

def get_connection():
    """Helper function to get a database connection that returns rows as dicts."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def get_file_by_id(file_id: int) -> Optional[Dict[str, Any]]:
    """Get file using file id."""
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM file_records WHERE id = ?", (file_id,))
        row = cursor.fetchone()
        return dict(row) if row else None

def get_file_by_name(name: str) -> Optional[Dict[str, Any]]:
    """Get file using file name."""
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM file_records WHERE name = ?", (name,))
        row = cursor.fetchone()
        return dict(row) if row else None

def create_file(name: str, path: str, description: str = "", source: str = "", metadata: str = "") -> int:
    """Create a new file record and return its generated ID."""
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO file_records (name, path, description, source, metadata)
            VALUES (?, ?, ?, ?, ?)
        ''', (name, path, description, source, metadata))
        conn.commit()
        return cursor.lastrowid

def update_file(file_id: int, name: Optional[str] = None, path: Optional[str] = None, description: Optional[str] = None) -> bool:
    """Update file (name, path, description) based on ID. Returns True if successful."""
    updates = []
    params = []
    
    if name is not None:
        updates.append("name = ?")
        params.append(name)
    if path is not None:
        updates.append("path = ?")
        params.append(path)
    if description is not None:
        updates.append("description = ?")
        params.append(description)
        
    if not updates:
        return False # Nothing to update
        
    query = f"UPDATE file_records SET {', '.join(updates)} WHERE id = ?"
    params.append(file_id)
    
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(query, tuple(params))
        conn.commit()
        return cursor.rowcount > 0

def delete_file(file_id: int) -> bool:
    """Delete file by ID. Returns True if successful."""
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM file_records WHERE id = ?", (file_id,))
        conn.commit()
        return cursor.rowcount > 0

def get_all_files() -> List[Dict[str, Any]]:
    """Get list of all files (file id, file name, file description)."""
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id, name, description FROM file_records")
        rows = cursor.fetchall()
        return [dict(row) for row in rows]
"""
Database module for SQLite operations.
Handles patient data queries.
"""

import sqlite3
from config import DB_PATH


def get_connection():
    """
    Establishes a connection to the SQLite database.
    
    Returns:
        sqlite3.Connection: Database connection object.
    """
    try:
        conn = sqlite3.connect(DB_PATH)
        return conn
    except Exception as e:
        print(f"Error connecting to database: {e}")
        return None


def get_patient_info(patient_id):
    """
    Retrieves patient information from the database.
    
    Args:
        patient_id (int): The ID of the patient to query.
    
    Returns:
        dict: A dictionary with keys 'name', 'age', 'condition', or None if not found.
    """
    try:
        conn = get_connection()
        if conn is None:
            return None
        
        cursor = conn.cursor()
        cursor.execute(
            "SELECT name, age, condition FROM patients WHERE id = ?",
            (patient_id,)
        )
        row = cursor.fetchone()
        conn.close()
        
        if row:
            return {
                "name": row[0],
                "age": row[1],
                "condition": row[2]
            }
        else:
            return None
    
    except Exception as e:
        print(f"Error querying patient info: {e}")
        return None


def create_patients_table():
    """
    Creates the patients table if it doesn't exist.
    """
    try:
        conn = get_connection()
        if conn is None:
            return False
        
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS patients (
                id INTEGER PRIMARY KEY,
                name TEXT,
                age INTEGER,
                condition TEXT
            )
        """)
        conn.commit()
        conn.close()
        return True
    
    except Exception as e:
        print(f"Error creating table: {e}")
        return False


def insert_sample_patients():
    """
    Inserts sample patient data into the database.
    """
    try:
        conn = get_connection()
        if conn is None:
            return False
        
        cursor = conn.cursor()
        
        sample_data = [
            (1, "John Smith", 45, "Hypertension"),
            (2, "Emma Johnson", 38, "Diabetes Type 2"),
            (3, "Robert Brown", 72, "Arthritis")
        ]
        
        cursor.executemany(
            "INSERT OR IGNORE INTO patients (id, name, age, condition) VALUES (?, ?, ?, ?)",
            sample_data
        )
        conn.commit()
        conn.close()
        return True
    
    except Exception as e:
        print(f"Error inserting sample data: {e}")
        return False

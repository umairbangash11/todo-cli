import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend', 'src'))

from backend.src.database.database import create_db_and_tables

def update_schema():
    """Update the database schema to match the models"""
    print("Updating database schema to match models...")

    try:
        create_db_and_tables()
        print("Schema updated successfully!")
        return True
    except Exception as e:
        print(f"Error updating schema: {e}")
        return False

if __name__ == "__main__":
    update_schema()
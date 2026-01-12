import os
from sqlalchemy import create_engine, inspect, text
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get database URL from environment
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://neondb_owner:npg_0HuQMmhN1krJ@ep-dark-sun-adngqycy-pooler.c-2.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require")

# Create engine with basic settings
engine = create_engine(DATABASE_URL)

def check_and_add_missing_columns():
    """Check for missing columns and add them to the users table"""

    # Get current database schema
    inspector = inspect(engine)
    columns_in_db = inspector.get_columns('users')
    db_column_names = {col['name'] for col in columns_in_db}

    # Define the expected columns that might be missing
    expected_columns = {'is_active', 'is_verified', 'created_at', 'updated_at'}

    print(f"Columns in database: {db_column_names}")
    print(f"Expected columns that might be missing: {expected_columns}")

    # Find missing columns
    missing_columns = expected_columns - db_column_names
    print(f"Missing columns: {missing_columns}")

    if missing_columns:
        print("Adding missing columns to the database...")

        with engine.connect() as conn:
            transaction = conn.begin()

            try:
                # Add missing columns one by one
                for col_name in missing_columns:
                    if col_name == 'is_active':
                        alter_stmt = "ALTER TABLE users ADD COLUMN IF NOT EXISTS is_active BOOLEAN DEFAULT TRUE"
                    elif col_name == 'is_verified':
                        alter_stmt = "ALTER TABLE users ADD COLUMN IF NOT EXISTS is_verified BOOLEAN DEFAULT FALSE"
                    elif col_name == 'created_at':
                        alter_stmt = "ALTER TABLE users ADD COLUMN IF NOT EXISTS created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP"
                    elif col_name == 'updated_at':
                        alter_stmt = "ALTER TABLE users ADD COLUMN IF NOT EXISTS updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP"
                    else:
                        # Add other potential column definitions here
                        continue

                    print(f"Executing: {alter_stmt}")
                    conn.execute(text(alter_stmt))

                transaction.commit()
                print("Missing columns added successfully!")

            except Exception as e:
                print(f"Error adding columns: {e}")
                transaction.rollback()
                raise
    else:
        print("No missing columns found.")

if __name__ == "__main__":
    check_and_add_missing_columns()
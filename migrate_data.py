import sqlite3
from database import get_db_connection

def migrate_data():
    # Extract records from SQLite
    sqlite_connection = sqlite3.connect("file:internships.db?mode=ro", uri=True)
    sqlite_cursor = sqlite_connection.cursor()

    sqlite_cursor.execute("SELECT company, position, status FROM applications")

    records = sqlite_cursor.fetchall()

    print("Records found:", len(records))
    sqlite_connection.close()

    # Connect to PostgreSQL
    postgres_connection = get_db_connection()
    postgres_cursor = postgres_connection.cursor()

    # Check for existing records
    postgres_cursor.execute("SELECT COUNT(*) FROM applications")
    existing_count = postgres_cursor.fetchone()[0]

    print("Existing PostgreSQL records:", existing_count) 
    
    # Prevent duplicate migrations
    if existing_count != 0:
        print("Migration stopped: PostgreSQL already contains records.")
        postgres_connection.close()
        return
    
    # Insert records
    postgres_cursor.executemany(
        "INSERT INTO applications (company, position, status) VALUES (%s, %s, %s)",
        records
    )

    # Save changes
    postgres_connection.commit()

    # Verify migration
    postgres_cursor.execute("SELECT COUNT(*) FROM applications")
    final_count = postgres_cursor.fetchone()[0]

    print("Total PostgreSQL records:", final_count)
    postgres_connection.close()


migrate_data()

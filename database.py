import psycopg
import os
from dotenv import load_dotenv

def get_db_connection():
    load_dotenv()
    connection = psycopg.connect(os.environ["DATABASE_URL"])
    return connection 

def initialize_database():
    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
            company TEXT NOT NULL,
            position TEXT NOT NULL,
            status TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()

if __name__ == "__main__":
    initialize_database()
    print("Database created successfully!")

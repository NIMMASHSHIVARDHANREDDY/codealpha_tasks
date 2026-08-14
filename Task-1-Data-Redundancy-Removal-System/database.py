import sqlite3


def create_database():
    """Create the records table if it does not already exist."""

    connection = sqlite3.connect("data.db")
    cursor = connection.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS records (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        email TEXT NOT NULL,
        phone TEXT NOT NULL
    )
    """)

    connection.commit()
    connection.close()


def insert_record(record):
    """Insert a unique record into the database."""

    connection = sqlite3.connect("data.db")
    cursor = connection.cursor()

    cursor.execute("""
    INSERT INTO records (id, name, email, phone)
    VALUES (?, ?, ?, ?)
    """, (
        record["id"],
        record["name"],
        record["email"],
        record["phone"]
    ))

    connection.commit()
    connection.close()

    print("Record successfully added to database.")


def get_all_records():
    """Return all records from the database."""

    connection = sqlite3.connect("data.db")
    cursor = connection.cursor()

    cursor.execute("""
    SELECT id, name, email, phone
    FROM records
    """)

    records = cursor.fetchall()

    connection.close()

    return records
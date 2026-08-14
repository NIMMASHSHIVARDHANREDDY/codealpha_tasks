import sqlite3
from fuzzywuzzy import fuzz


def check_record(record):
    """
    Classify a new record as:
    REDUNDANT, FALSE POSITIVE, or UNIQUE.
    """

    connection = sqlite3.connect("data.db")
    cursor = connection.cursor()

    # Get all existing records
    cursor.execute("SELECT id, name, email, phone FROM records")
    existing_records = cursor.fetchall()

    for existing in existing_records:

        existing_id = existing[0]
        existing_name = existing[1]
        existing_email = existing[2]
        existing_phone = existing[3]

        # ------------------------------------------------
        # 1. Check for exact duplicate
        # ------------------------------------------------
        if (
            record["id"] == existing_id
            or record["email"].lower() == existing_email.lower()
            or record["phone"] == existing_phone
        ):
            connection.close()
            return "REDUNDANT", "Exact duplicate found"

        # ------------------------------------------------
        # 2. Check for similar name
        # ------------------------------------------------
        name_similarity = fuzz.ratio(
            record["name"].lower(),
            existing_name.lower()
        )

        # Similarity threshold = 80%
        if name_similarity >= 80:
            connection.close()
            return (
                "FALSE POSITIVE",
                f"Similar name found ({name_similarity}% similarity)"
            )

    connection.close()

    # ------------------------------------------------
    # 3. No duplicate or similar record
    # ------------------------------------------------
    return "UNIQUE", "No duplicate or similar record found"
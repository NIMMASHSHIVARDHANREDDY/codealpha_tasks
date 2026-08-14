from validator import validate_record
from duplicate_checker import check_record
from database import create_database, insert_record


def process_record(record):
    """
    Validate, classify, and process a new record.
    """

    print("\n========================================")
    print("       DATA REDUNDANCY REMOVAL SYSTEM")
    print("========================================")

    # Step 1: Validate the record
    print("\n[1] Validating data...")

    is_valid, validation_messages = validate_record(record)

    if not is_valid:
        print("Result: INVALID")
        print("Errors:")

        for error in validation_messages:
            print("-", error)

        print("\nRecord rejected.")
        return

    print("Result: VALID")

    # Step 2: Check for duplicate or similar data
    print("\n[2] Checking existing database...")

    classification, message = check_record(record)

    print("Classification:", classification)
    print("Message:", message)

    # Step 3: Decide what to do with the record
    if classification == "REDUNDANT":
        print("\nRecord rejected because it already exists.")

    elif classification == "FALSE POSITIVE":
        print("\nRecord requires manual verification.")

    elif classification == "UNIQUE":
        print("\nRecord is unique.")
        print("Adding record to database...")

        insert_record(record)


# ----------------------------------------
# TEST RECORD
# ----------------------------------------

create_database()

print("\n========================================")
print("          ENTER NEW RECORD")
print("========================================")

record_id = int(input("Enter ID: "))
name = input("Enter Name: ")
email = input("Enter Email: ")
phone = input("Enter Phone: ")

new_record = {
    "id": record_id,
    "name": name,
    "email": email,
    "phone": phone
}

process_record(new_record)
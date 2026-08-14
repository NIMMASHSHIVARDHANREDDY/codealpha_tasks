import sqlite3

# Connect to the database
connection = sqlite3.connect("data.db")

# Create cursor
cursor = connection.cursor()

# Get all records
cursor.execute("SELECT id, name, email, phone FROM records")

records = cursor.fetchall()

print("===== DATABASE RECORDS =====")

for record in records:
    print(f"ID: {record[0]}")
    print(f"Name: {record[1]}")
    print(f"Email: {record[2]}")
    print(f"Phone: {record[3]}")
    print("----------------------------")

# Close connection
connection.close()
from duplicate_checker import check_record

# TEST 1: REDUNDANT

# Same ID as an existing record

redundant_record = {
"id": 101,
"name": "John Smith",
"email": "[john@gmail.com](mailto:john@gmail.com)",
"phone": "9876543210"
}

classification, message = check_record(redundant_record)

print("TEST 1 - REDUNDANT")
print("Classification:", classification)
print("Message:", message)
print()

# TEST 2: FALSE POSITIVE

# Similar name, but different email and phone

false_positive_record = {
"id": 104,
"name": "Jon Smith",
"email": "[jonsmith@gmail.com](mailto:jonsmith@gmail.com)",
"phone": "9876543213"
}

classification, message = check_record(false_positive_record)

print("TEST 2 - FALSE POSITIVE")
print("Classification:", classification)
print("Message:", message)
print()

# TEST 3: UNIQUE

# Completely new record

unique_record = {
"id": 119,
"name": "Olivia Taylor",
"email": "[olivia.taylor119@gmail.com](mailto:olivia.taylor119@gmail.com)",
"phone": "9876543228"
}

classification, message = check_record(unique_record)

print("TEST 3 - UNIQUE")
print("Classification:", classification)
print("Message:", message)

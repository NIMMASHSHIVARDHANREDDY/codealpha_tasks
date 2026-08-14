from validator import validate_record


# Test 1: Valid record
valid_record = {
    "id": 104,
    "name": "Bob Wilson",
    "email": "bob@gmail.com",
    "phone": "9876543213"
}

is_valid, messages = validate_record(valid_record)

print("TEST 1 - VALID RECORD")
print("Result:", is_valid)
print("Message:", messages)
print()


# Test 2: Invalid record
invalid_record = {
    "id": -5,
    "name": "Bob123",
    "email": "bobgmail.com",
    "phone": "123"
}

is_valid, messages = validate_record(invalid_record)

print("TEST 2 - INVALID RECORD")
print("Result:", is_valid)
print("Errors:", messages)
# Test 3: Missing name
missing_name_record = {
    "id": 105,
    "name": "",
    "email": "test@gmail.com",
    "phone": "9876543214"
}

is_valid, messages = validate_record(missing_name_record)

print("TEST 3 - MISSING NAME")
print("Result:", is_valid)
print("Errors:", messages)
print()


# Test 4: Invalid email and phone
invalid_contact_record = {
    "id": 106,
    "name": "Sarah Wilson",
    "email": "sarahgmail.com",
    "phone": "98765"
}

is_valid, messages = validate_record(invalid_contact_record)

print("TEST 4 - INVALID CONTACT DETAILS")
print("Result:", is_valid)
print("Errors:", messages)
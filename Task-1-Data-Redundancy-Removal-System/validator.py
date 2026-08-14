import re


def validate_id(record_id):
    """Check whether the ID is a positive integer."""
    return isinstance(record_id, int) and record_id > 0


def validate_name(name):
    """Check whether the name contains only letters and spaces."""
    if not isinstance(name, str) or not name.strip():
        return False

    return bool(re.fullmatch(r"[A-Za-z ]+", name.strip()))


def validate_email(email):
    """Check whether the email has a valid basic format."""
    if not isinstance(email, str):
        return False

    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    return bool(re.fullmatch(pattern, email.strip()))


def validate_phone(phone):
    """Check whether the phone number contains exactly 10 digits."""
    phone = str(phone).strip()
    return phone.isdigit() and len(phone) == 10


def validate_record(record):
    """Validate all fields of a record."""

    errors = []

    if not validate_id(record.get("id")):
        errors.append("Invalid ID")

    if not validate_name(record.get("name")):
        errors.append("Invalid name")

    if not validate_email(record.get("email")):
        errors.append("Invalid email")

    if not validate_phone(record.get("phone")):
        errors.append("Invalid phone number")

    if errors:
        return False, errors

    return True, ["Record is valid"]
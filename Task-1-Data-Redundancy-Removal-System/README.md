# Data Redundancy Removal System

## 1. Project Overview

The **Data Redundancy Removal System** is a Python-based application designed to prevent duplicate and unreliable data from being stored in a database.

The system validates incoming records, compares them with existing database records, identifies redundant data, detects potential false positives using similarity matching, and stores only unique and verified records.

## 2. Problem Statement

Duplicate and inaccurate data can reduce database efficiency, increase storage requirements, and affect the accuracy and reliability of information.

This project provides a systematic approach to validate new data, compare it with existing records, detect duplicates and potential matches, and prevent redundant records from being added to the database.

## 3. Objectives

The main objectives of this project are:

- Identify and classify redundant data.
- Detect potential false-positive records.
- Validate incoming data before database insertion.
- Compare new records with existing database records.
- Prevent duplicate records from being added.
- Insert only unique and verified records.
- Improve database accuracy and efficiency.

## 4. Key Features

### 4.1 Data Validation

The system validates the following fields:

- ID
- Name
- Email
- Phone Number

Invalid records are rejected before database processing.

### 4.2 Duplicate Detection

The system compares incoming records with existing database records using:

- ID
- Email
- Phone Number

If an exact match is found, the record is classified as:

**REDUNDANT**

The record is rejected and is not inserted into the database.

### 4.3 False-Positive Detection

The system uses name similarity matching to identify records that may represent the same entity but are not exact duplicates.

Such records are classified as:

**FALSE POSITIVE**

These records require manual verification before they can be inserted.

### 4.4 Unique Data Detection

If no duplicate or sufficiently similar record is found, the incoming record is classified as:

**UNIQUE**

The record can then be inserted into the database.

## 5. System Workflow

```text
                    User Input
                        |
                        v
                 Data Validation
                        |
             +----------+----------+
             |                     |
          Invalid                 Valid
             |                     |
             v                     v
           Reject        Duplicate & Similarity Check
                                  |
                   +--------------+--------------+
                   |              |              |
                   v              v              v
               REDUNDANT    FALSE POSITIVE     UNIQUE
                   |              |              |
                   v              v              v
                 Reject     Manual Verification  Insert
                                  |
                           +------+------+
                           |             |
                        Verified      Rejected
                           |             |
                           v             v
                         Insert        Reject
                       into Database
```
## 6. Technologies Used

The following technologies and tools were used to develop the system:

- **Python 3.13** – Main programming language.
- **SQLite** – Lightweight database used to store records.
- **FuzzyWuzzy** – Used for similarity matching and false-positive detection.
- **Python-Levenshtein** – Improves string similarity comparison performance.
- **Regular Expressions (Regex)** – Used for input validation.
- **Visual Studio Code (VS Code)** – Development environment.
- **Virtual Environment (venv)** – Used to isolate project dependencies.

## 7. Project Structure

The project is organized into separate Python modules for database management, validation, duplicate detection, testing, and documentation.

```text
Data_Redundancy_Removal_System/
│
├── database.py
├── duplicate_checker.py
├── main.py
├── validator.py
├── view_database.py
├── test_validator.py
├── test_duplicate_checker.py
├── test_cases.txt
├── data.db
├── README.md
├── screenshots/
└── venv/
```
## 8. Database Structure

The system uses **SQLite** as the database management system. The database file is named `data.db`.

### Records Table

The `records` table stores the verified data entries.

| Field | Data Type | Description |
|---|---|---|
| ID | INTEGER | Unique record identifier |
| Name | TEXT | Person/entity name |
| Email | TEXT | Email address |
| Phone | TEXT | Phone number |

### Database Operations

The system performs the following database operations:

1. Creates the SQLite database if it does not already exist.
2. Creates the `records` table.
3. Reads existing records for comparison.
4. Checks incoming records before insertion.
5. Inserts only unique and verified records.
6. Prevents redundant records from being stored.
7. Displays stored records when requested.

This approach helps maintain database accuracy and reduces unnecessary duplicate data.

## 9. Validation Rules

Before checking for duplicates, every incoming record is validated to ensure that the data follows the required format.

### ID Validation

- Must be a positive integer.
- Cannot be empty.
- Invalid IDs are rejected.

### Name Validation

- Must contain letters and spaces.
- Cannot be empty.
- Names containing invalid characters are rejected.

### Email Validation

- Must follow a valid basic email format.
- Cannot be empty.
- Invalid email addresses are rejected.

### Phone Number Validation

- Must contain exactly 10 digits.
- Cannot contain letters or special characters.
- Invalid phone numbers are rejected.

### Validation Result

If all fields pass validation, the record proceeds to duplicate and similarity checking.

If one or more fields fail validation, the record is rejected and is not processed further.

## 10. Data Classification

After validation, the system compares the incoming record with existing database records and classifies it into one of three categories.

### 10.1 REDUNDANT

A record is classified as **REDUNDANT** when an exact match is found using:

- ID
- Email
- Phone Number

**Action:** The record is rejected and is not inserted into the database.

**Example:**

```text
Classification: REDUNDANT
Message: Exact duplicate found
Record rejected because it already exists.
```
### 10.2 FALSE POSITIVE

A record is classified as **FALSE POSITIVE** when it is highly similar to an existing record but is not an exact duplicate.

The system uses name similarity matching to identify these cases.

**Action:** The record is not automatically inserted and requires manual verification.

**Example:**

```text
Classification: FALSE POSITIVE
Message: Similar name found
Record requires manual verification.


### Section 10.3 — Copy this entire block

```
### 10.3 UNIQUE

A record is classified as **UNIQUE** when no duplicate or sufficiently similar existing record is found.

**Action:** The record is accepted and inserted into the database.

**Example:**

```text
Classification: UNIQUE
Message: No duplicate or similar record found
Record is unique.
Adding record to database...
Record successfully added to database.


### Section 11 — Testing Performed

```
## 11. Testing Performed

The system was tested using multiple test cases to verify data validation, duplicate detection, false-positive detection, and unique record insertion.

| Test Case | Expected Result | Status |
|---|---|---|
| Valid record | Accepted | PASS |
| Invalid ID | Rejected | PASS |
| Invalid name | Rejected | PASS |
| Invalid email | Rejected | PASS |
| Invalid phone | Rejected | PASS |
| Duplicate ID | REDUNDANT | PASS |
| Duplicate email | REDUNDANT | PASS |
| Duplicate phone | REDUNDANT | PASS |
| Similar name | FALSE POSITIVE | PASS |
| Completely new record | UNIQUE | PASS |
| Unique record insertion | Database updated | PASS |
| Duplicate insertion attempt | Rejected | PASS |

## 12. Example Results

### 12.1 Unique Record

```text
Classification: UNIQUE
Message: No duplicate or similar record found
Record is unique.
Adding record to database...
Record successfully added to database.
```
### 12.2 Redundant Record
Classification: REDUNDANT
Message: Exact duplicate found
Record rejected because it already exists.

### Section 12.3 — False Positive Record

```
### 12.3 False Positive Record

```text
Classification: FALSE POSITIVE
Message: Similar name found
Record requires manual verification.
```

### Section 13 — Future Improvements

```
## 13. Future Improvements

Possible future improvements for the system include:

- Add a graphical user interface (GUI).
- Add support for larger databases.
- Improve similarity matching accuracy.
- Add automated duplicate resolution.
- Add detailed logging and reporting.
- Add additional validation rules.
- Add support for importing data from CSV and Excel files.
```
## 14. Conclusion

The **Data Redundancy Removal System** provides a structured approach to maintaining clean and reliable database records.

By combining data validation, exact duplicate detection, similarity matching, and database verification, the system helps prevent redundant data from being stored while allowing unique and verified records to be inserted.

The project demonstrates the practical use of **Python, SQLite, regular expressions, and similarity matching** to solve a real-world data management problem.

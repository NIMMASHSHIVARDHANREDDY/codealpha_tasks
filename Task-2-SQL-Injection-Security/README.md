🛡️ SQL Injection Security & Data Leak Prevention System
Project Overview

The SQL Injection Security & Data Leak Prevention System is a Python-based web security application designed to protect user data from SQL injection attacks and unauthorized access.

The system combines SQL injection detection, parameterized SQL queries, AES-256-GCM encryption, secure password hashing, capability-based authorization, attack logging, and a security dashboard.

Problem Statement

SQL injection is a common web application security vulnerability that can allow attackers to manipulate database queries and access sensitive information.

This project provides multiple security layers to detect malicious input, prevent unauthorized database operations, encrypt sensitive information, and record suspicious activity.

Objectives
Detect SQL injection attempts
Prevent malicious SQL queries
Protect sensitive user information
Encrypt sensitive data using AES-256-GCM
Secure passwords using PBKDF2-SHA256
Implement capability-based authorization
Maintain security attack logs
Provide a security monitoring dashboard
Provide a lightweight web-based security system
Key Features
1. SQL Injection Detection

The system analyzes incoming user input for common SQL injection patterns.

Examples include:

OR-based injection
UNION SELECT
DROP TABLE
DELETE FROM
INSERT INTO
SQL comments
Information schema access

Detected attacks are blocked before database access.

2. Parameterized SQL Queries

The application uses parameterized SQL queries instead of directly concatenating user input into SQL statements.

Example query:

SELECT username, password_hash
FROM users
WHERE username = ?

This prevents user input from being interpreted as SQL commands.

3. AES-256-GCM Encryption

Sensitive user information such as email addresses is encrypted using AES-256-GCM.

AES-256 provides strong symmetric encryption while GCM provides authenticated encryption.

The encryption key is stored locally in:

aes.key

The key should never be uploaded to a public repository.

4. Secure Password Storage

Passwords are never stored as plaintext.

The project uses:

PBKDF2-HMAC-SHA256

with a unique random salt for each password.

5. Capability-Based Authorization

After successful login, the server generates a temporary capability code.

The capability:

Is randomly generated
Expires after 10 minutes
Is stored as a SHA-256 hash
Can only be used once
Is associated with the authenticated username

Protected resources require a valid capability code.

6. Double-Layer Security

The protected data endpoint uses two security layers.

Security flow:

User Request
↓
SQL Injection Detection
↓
Capability Validation
↓
Parameterized SQL Query
↓
Encrypted Data Decryption
↓
Protected Response

An attacker must pass both security layers before accessing protected information.

7. Attack Logging

Detected SQL injection attempts are recorded with:

Attack ID
IP address
Username
Attack type
Request information
Timestamp

Security logs can be accessed through:

GET /security/logs

8. Security Dashboard

The project includes a browser-based dashboard displaying:

System status
Number of detected attacks
Encryption status
Capability security status
Security layers
Detected security events

Dashboard:

http://127.0.0.1:8000/

Technology Stack
Backend
Python
FastAPI
Uvicorn
Database
SQLite
Security
AES-256-GCM
PBKDF2-HMAC-SHA256
SHA-256
Parameterized SQL queries
SQL injection detection
Capability-based authorization
Frontend
HTML
CSS
API Endpoints
Method	Endpoint	Purpose
GET	/	Security dashboard
GET	/health	System health check
POST	/register	Register a user
POST	/login	Authenticate a user
POST	/protected-data	Access protected user data
GET	/security/logs	View security attack logs
Example SQL Injection Detection

Example malicious input:

' OR 1=1 --

Expected response:

{
"detail": "SQL injection attempt detected and blocked"
}

HTTP status:

403

Example Successful Login

{
"message": "Login successful",
"username": "shashi3",
"password_verified": true,
"capability_code": "temporary-code",
"expires_in_minutes": 10
}

The capability code is temporary and should not be shared publicly.

Example Protected Data Request

Request:

{
"username": "shashi3",
"capability_code": "temporary-code"
}

Successful response:

{
"message": "Protected data accessed successfully",
"username": "shashi3",
"security": "Capability validated"
}

Installation

Clone the project:

git clone <YOUR-GITHUB-REPOSITORY>

Move into the project directory:

cd SQL-Injection-Security

Install dependencies:

pip install -r requirements.txt

Running the Application

Start the FastAPI server:

uvicorn main:app --reload

Open the dashboard:

http://127.0.0.1:8000/

Open API documentation:

http://127.0.0.1:8000/docs

Health check:

http://127.0.0.1:8000/health

Security Architecture

Internet
↓
FastAPI Server
↓
SQL Injection Detection + Authentication
↓
Password Verification
↓
Capability Validation
↓
Parameterized SQL
↓
SQLite Database
↓
AES-256-GCM Encrypted Sensitive Data

Security Testing

The project was tested using the following scenarios.

Normal Registration

User registration → Successful

Password Authentication

Valid credentials → Successful login

SQL Injection

Test input:

' OR 1=1 --

Result:

Blocked and logged

Invalid Capability

Test input:

INVALID-CAPABILITY

Result:

Access denied

Protected Data Access

Test:

Valid username + valid capability

Result:

Protected data returned

Attack Logging

Detected attacks are stored in the security database and displayed on the security dashboard.

Project Results

The completed system successfully demonstrates:

SQL injection detection
SQL injection prevention
Secure database queries
AES-256-GCM encryption
Secure password storage
Capability-based access control
Double-layer security
Attack monitoring
Security dashboard
Project Structure

SQL-Injection-Security/

├── main.py
├── requirements.txt
├── README.md
├── .gitignore
├── security.db
└── aes.key

Important:

security.db and aes.key are local files and should not be uploaded to a public GitHub repository.

Future Improvements

Possible future improvements include:

PostgreSQL database
JWT authentication
HTTPS deployment
Rate limiting
Web Application Firewall
Machine-learning-based attack detection
Cloud database integration
Docker deployment
Real-time security monitoring
Role-based access control
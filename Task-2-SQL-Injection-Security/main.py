from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse, PlainTextResponse, Response
from fastapi.responses import FileResponse
from pydantic import BaseModel
import sqlite3
import os
import secrets
import re
import hashlib
import hmac
from datetime import datetime, timedelta

from cryptography.hazmat.primitives.ciphers.aead import AESGCM


# ==================================================
# APPLICATION
# ==================================================

app = FastAPI(
    title="SQL Injection Detection System",
    description="Cloud-based system for detecting SQL injection and preventing data leaks",
    version="1.0"
)

DATABASE = "security.db"

# ==================================================
# GOOGLE SEARCH ENGINE FILES
# ==================================================

@app.get("/googleb618364bebe0f8c0.html")
def google_verification():
    return FileResponse("googleb618364bebe0f8c0.html")

@app.get("/robots.txt", response_class=PlainTextResponse)
def robots_txt():
    return """User-agent: *
Allow: /

Sitemap: https://sql-injection-security.onrender.com/sitemap.xml
"""


@app.get("/sitemap.xml")
def sitemap_xml():
    return Response(
        content="""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
    <url>
        <loc>https://sql-injection-security.onrender.com/</loc>
    </url>
</urlset>""",
        media_type="application/xml"
    )


# ==================================================
# AES-256 KEY
# ==================================================

KEY_FILE = "aes.key"


def get_encryption_key():

    # Cloud deployment: read AES key from environment variable
    environment_key = os.getenv("AES_KEY")

    if environment_key:
        try:
            key = bytes.fromhex(environment_key)
        except ValueError:
            raise RuntimeError(
                "AES_KEY environment variable must contain a valid hexadecimal key"
            )

        if len(key) != 32:
            raise RuntimeError(
                "AES_KEY must be exactly 32 bytes (64 hexadecimal characters)"
            )

        return key

    # Local development: use aes.key
    if not os.path.exists(KEY_FILE):

        key = AESGCM.generate_key(bit_length=256)

        with open(KEY_FILE, "wb") as file:
            file.write(key)

    with open(KEY_FILE, "rb") as file:
        key = file.read()

    if len(key) != 32:
        raise RuntimeError(
            "AES-256 key must be exactly 32 bytes"
        )

    return key


AES_KEY = get_encryption_key()


# ==================================================
# AES-256-GCM
# ==================================================

def encrypt_data(data: str):

    aes = AESGCM(AES_KEY)

    nonce = secrets.token_bytes(12)

    encrypted = aes.encrypt(
        nonce,
        data.encode(),
        None
    )

    return (nonce + encrypted).hex()


def decrypt_data(data: str):

    raw = bytes.fromhex(data)

    nonce = raw[:12]

    encrypted = raw[12:]

    aes = AESGCM(AES_KEY)

    decrypted = aes.decrypt(
        nonce,
        encrypted,
        None
    )

    return decrypted.decode()


# ==================================================
# PASSWORD HASHING
# ==================================================

def hash_password(password: str):

    salt = secrets.token_bytes(16)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt,
        200000
    )

    return salt.hex() + ":" + password_hash.hex()


def verify_password(
    password: str,
    stored_password: str
):

    try:

        salt_hex, hash_hex = stored_password.split(":")

        salt = bytes.fromhex(salt_hex)

        calculated_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode(),
            salt,
            200000
        )

        return hmac.compare_digest(
            calculated_hash.hex(),
            hash_hex
        )

    except Exception:

        return False


# ==================================================
# DATABASE
# ==================================================

def get_db():

    conn = sqlite3.connect(DATABASE)

    conn.row_factory = sqlite3.Row

    return conn

    # ==================================================
# DATABASE INITIALIZATION
# ==================================================

def initialize_database():

    conn = get_db()

    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email_encrypted TEXT NOT NULL,
            password_hash TEXT NOT NULL
        )
        """
    )

    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS security_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ip TEXT,
            username TEXT,
            attack_type TEXT,
            request_data TEXT,
            created_at TEXT
        )
        """
    )

    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS capabilities (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            capability_hash TEXT UNIQUE NOT NULL,
            expires_at TEXT NOT NULL,
            used INTEGER DEFAULT 0
        )
        """
    )

    conn.commit()
    conn.close()


initialize_database()


# ==================================================
# SQL INJECTION DETECTION
# ==================================================

SQL_INJECTION_PATTERNS = [

    r"(\bor\b|\band\b)\s+\d+\s*=\s*\d+",

    r"union\s+select",

    r"select\s+.*\s+from",

    r"insert\s+into",

    r"delete\s+from",

    r"drop\s+table",

    r"update\s+.*\s+set",

    r"--",

    r"/\*",

    r"\*/",

    r";\s*(drop|delete|update|insert|select)",

    r"information_schema",

    r"xp_cmdshell"
]


def detect_sql_injection(value: str):

    value = value.lower()

    for pattern in SQL_INJECTION_PATTERNS:

        if re.search(pattern, value):

            return True

    return False


# ==================================================
# SECURITY LOGGING
# ==================================================

def log_attack(
    ip_address,
    username,
    attack_type,
    request_data
):

    conn = get_db()

    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS security_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ip TEXT,
            username TEXT,
            attack_type TEXT,
            request_data TEXT,
            created_at TEXT
        )
        """
    )

    conn.execute(
        """
        INSERT INTO security_logs
        (ip, username, attack_type, request_data, created_at)
        VALUES (?, ?, ?, ?, datetime('now'))
        """,
        (
            ip_address,
            username,
            attack_type,
            request_data
        )
    )

    conn.commit()

    conn.close()


# ==================================================
# CAPABILITY SYSTEM
# ==================================================

def create_capability(username: str):

    capability = secrets.token_urlsafe(32)

    capability_hash = hashlib.sha256(
        capability.encode()
    ).hexdigest()

    expires_at = datetime.utcnow() + timedelta(
        minutes=10
    )

    conn = get_db()

    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS capabilities (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            capability_hash TEXT UNIQUE NOT NULL,
            expires_at TEXT NOT NULL,
            used INTEGER DEFAULT 0
        )
        """
    )

    conn.execute(
        """
        INSERT INTO capabilities
        (username, capability_hash, expires_at)
        VALUES (?, ?, ?)
        """,
        (
            username,
            capability_hash,
            expires_at.isoformat()
        )
    )

    conn.commit()

    conn.close()

    return capability


def validate_capability(
    capability: str,
    username: str
):

    if not capability:

        return False

    capability_hash = hashlib.sha256(
        capability.encode()
    ).hexdigest()

    conn = get_db()

    record = conn.execute(
        """
        SELECT *
        FROM capabilities
        WHERE capability_hash = ?
        AND username = ?
        """,
        (
            capability_hash,
            username
        )
    ).fetchone()

    if not record:

        conn.close()

        return False

    if record["used"] == 1:

        conn.close()

        return False

    expires_at = datetime.fromisoformat(
        record["expires_at"]
    )

    if datetime.utcnow() > expires_at:

        conn.close()

        return False

    conn.execute(
        """
        UPDATE capabilities
        SET used = 1
        WHERE capability_hash = ?
        """,
        (capability_hash,)
    )

    conn.commit()

    conn.close()

    return True


# ==================================================
# REQUEST MODELS
# ==================================================

class UserRegistration(BaseModel):

    username: str
    email: str
    password: str


class LoginRequest(BaseModel):

    username: str
    password: str


class UserDataRequest(BaseModel):

    username: str
    capability_code: str


# ==================================================
# HOME
# ==================================================

@app.get("/", response_class=HTMLResponse)
def dashboard():

    conn = get_db()

    logs = conn.execute(
        """
        SELECT *
        FROM security_logs
        ORDER BY id DESC
        """
    ).fetchall()

    attack_count = len(logs)

    conn.close()

    rows = ""

    for log in logs:

        rows += f"""
        <tr>
            <td>{log["id"]}</td>
            <td>{log["ip"]}</td>
            <td>{log["username"]}</td>
            <td>{log["attack_type"]}</td>
            <td>{log["created_at"]}</td>
        </tr>
        """

    html = f"""
    <!DOCTYPE html>

    <html>

    <head>

        <title>SQL Security Dashboard</title>

        <style>

            body {{
                font-family: Arial, sans-serif;
                background: #f4f6f8;
                margin: 0;
                padding: 0;
            }}

            header {{
                background: #111827;
                color: white;
                padding: 25px;
                text-align: center;
            }}

            .container {{
                width: 90%;
                max-width: 1100px;
                margin: 30px auto;
            }}

            .cards {{
                display: grid;
                grid-template-columns:
                    repeat(auto-fit, minmax(200px, 1fr));
                gap: 20px;
            }}

            .card {{
                background: white;
                padding: 25px;
                border-radius: 12px;
                box-shadow:
                    0 3px 10px rgba(0,0,0,0.1);
            }}

            .card h2 {{
                margin: 0;
                font-size: 30px;
            }}

            .card p {{
                color: #555;
            }}

            .status {{
                color: green;
                font-weight: bold;
            }}

            table {{
                width: 100%;
                border-collapse: collapse;
                background: white;
                margin-top: 30px;
                border-radius: 10px;
                overflow: hidden;
            }}

            th, td {{
                padding: 14px;
                border-bottom: 1px solid #ddd;
                text-align: left;
            }}

            th {{
                background: #111827;
                color: white;
            }}

            .security {{
                margin-top: 30px;
                background: white;
                padding: 25px;
                border-radius: 12px;
            }}

        </style>

    </head>

    <body>

        <header>

            <h1>🛡️ SQL Injection Security Dashboard</h1>

            <p>
                Data Leak Detection & Prevention System
            </p>

        </header>


        <div class="container">

            <div class="cards">

                <div class="card">

                    <h2>{attack_count}</h2>

                    <p>
                        SQL Injection Attacks Detected
                    </p>

                </div>


                <div class="card">

                    <h2 class="status">
                        ACTIVE
                    </h2>

                    <p>
                        System Status
                    </p>

                </div>


                <div class="card">

                    <h2>AES-256</h2>

                    <p>
                        Data Encryption
                    </p>

                </div>


                <div class="card">

                    <h2>ENABLED</h2>

                    <p>
                        Capability Security
                    </p>

                </div>

            </div>


            <div class="security">

                <h2>Security Layers</h2>

                <p>✅ SQL Injection Detection</p>

                <p>✅ Parameterized SQL Queries</p>

                <p>✅ AES-256-GCM Encryption</p>

                <p>✅ PBKDF2 Password Hashing</p>

                <p>✅ Capability-Based Authorization</p>

                <p>✅ Security Attack Logging</p>

            </div>


            <h2>Detected Security Events</h2>

            <table>

                <tr>

                    <th>ID</th>

                    <th>IP Address</th>

                    <th>Username</th>

                    <th>Attack Type</th>

                    <th>Time</th>

                </tr>

                {rows}

            </table>

        </div>

    </body>

    </html>
    """

    return html


# ==================================================
# HEALTH
# ==================================================

@app.get("/health")
def health():

    conn = get_db()

    try:

        conn.execute("SELECT 1")

        return {

            "status": "healthy",

            "database": "connected",

            "encryption": "AES-256-GCM",

            "sql_injection_detection": "enabled",

            "password_security": "PBKDF2-SHA256",

            "capability_security": "enabled"

        }

    finally:

        conn.close()


# ==================================================
# REGISTER
# ==================================================

@app.post("/register")
def register_user(
    request: Request,
    user: UserRegistration
):

    if (
        detect_sql_injection(user.username)
        or
        detect_sql_injection(user.email)
        or
        detect_sql_injection(user.password)
    ):

        log_attack(
            request.client.host,
            user.username,
            "SQL Injection",
            str(user)
        )

        raise HTTPException(
            status_code=403,
            detail="SQL injection attempt detected and blocked"
        )

    encrypted_email = encrypt_data(
        user.email
    )

    password_hash = hash_password(
        user.password
    )

    conn = get_db()

    try:

        conn.execute(
            """
            INSERT INTO users
            (username, email_encrypted, password_hash)
            VALUES (?, ?, ?)
            """,
            (
                user.username,
                encrypted_email,
                password_hash
            )
        )

        conn.commit()

        return {

            "message":
                "User registered successfully",

            "username":
                user.username,

            "encryption":
                "AES-256-GCM",

            "password_security":
                "PBKDF2-SHA256",

            "sql_protection":
                "enabled"

        }

    except sqlite3.IntegrityError:

        raise HTTPException(
            status_code=409,
            detail="Username already exists"
        )

    finally:

        conn.close()


# ==================================================
# LOGIN
# ==================================================

@app.post("/login")
def login_user(
    request: Request,
    user: LoginRequest
):

    if (
        detect_sql_injection(user.username)
        or
        detect_sql_injection(user.password)
    ):

        log_attack(
            request.client.host,
            user.username,
            "SQL Injection",
            str(user)
        )

        raise HTTPException(
            status_code=403,
            detail="SQL injection attempt detected and blocked"
        )

    conn = get_db()

    user_record = conn.execute(
        """
        SELECT username, password_hash
        FROM users
        WHERE username = ?
        """,
        (user.username,)
    ).fetchone()

    conn.close()

    if not user_record:

        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

    if not verify_password(
        user.password,
        user_record["password_hash"]
    ):

        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

    capability = create_capability(
        user.username
    )

    return {

        "message":
            "Login successful",

        "username":
            user.username,

        "password_verified":
            True,

        "capability_code":
            capability,

        "expires_in_minutes":
            10

    }


# ==================================================
# PROTECTED DATA
# ==================================================

@app.post("/protected-data")
def protected_data(
    request: Request,
    data: UserDataRequest
):

    if detect_sql_injection(data.username):

        log_attack(
            request.client.host,
            data.username,
            "SQL Injection",
            str(data)
        )

        raise HTTPException(
            status_code=403,
            detail="SQL injection attempt detected and blocked"
        )

    valid = validate_capability(
        data.capability_code,
        data.username
    )

    if not valid:

        raise HTTPException(
            status_code=403,
            detail=
            "Invalid, expired, or already used capability code"
        )

    conn = get_db()

    user = conn.execute(
        """
        SELECT id, username, email_encrypted
        FROM users
        WHERE username = ?
        """,
        (data.username,)
    ).fetchone()

    conn.close()

    if not user:

        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    email = decrypt_data(
        user["email_encrypted"]
    )

    return {

        "message":
            "Protected data accessed successfully",

        "id":
            user["id"],

        "username":
            user["username"],

        "email":
            email,

        "security":
            "Capability validated"

    }


# ==================================================
# SECURITY LOGS
# ==================================================

@app.get("/security/logs")
def security_logs():

    conn = get_db()

    logs = conn.execute(
        """
        SELECT *
        FROM security_logs
        ORDER BY id DESC
        """
    ).fetchall()

    conn.close()

    return {

        "total_attacks":
            len(logs),

        "logs":
            [dict(log) for log in logs]

    }
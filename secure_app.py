import sqlite3
import os
import subprocess
import bcrypt

# Load secrets securely from environment variables
API_SECRET_KEY = os.environ.get("API_SECRET_KEY")

def init_db():
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, username TEXT UNIQUE, password BLOB)")
    
    admin_pass = os.environ.get("INITIAL_ADMIN_PASS")
    if admin_pass:
        # Strong salted password hashing using bcrypt
        hashed_pw = bcrypt.hashpw(admin_pass.encode("utf-8"), bcrypt.gensalt())
        cursor.execute(
            "INSERT OR IGNORE INTO users (username, password) VALUES (?, ?)",
            ("admin", hashed_pw)
        )
    conn.commit()
    conn.close()

def login(username, password):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    
    # Parameterized query prevents SQL Injection
    cursor.execute("SELECT password FROM users WHERE username = ?", (username,))
    row = cursor.fetchone()
    conn.close()
    
    if row and bcrypt.checkpw(password.encode("utf-8"), row[0]):
        print("Login successful!")
        return True
    else:
        print("Invalid credentials.")
        return False

def ping_server(host):
    # Safe subprocess execution without shell=True prevents Command Injection
    if not host.replace(".", "").isalnum():
        raise ValueError("Invalid hostname format.")
    subprocess.run(["ping", "-c", "1", host], check=False)

if __name__ == "__main__":
    init_db()
    u = input("Username: ")
    p = input("Password: ")
    login(u, p)

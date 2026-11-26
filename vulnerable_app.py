import sqlite3
import hashlib
import os

# Hardcoded sensitive credentials
API_SECRET_KEY = "sk_live_98234823948_secret_token"
ADMIN_PASS = "Admin@1234"

def init_db():
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, username TEXT, password TEXT)")
    # Weak MD5 password hashing
    default_pw = hashlib.md5(ADMIN_PASS.encode()).hexdigest()
    cursor.execute(f"INSERT INTO users (username, password) VALUES ('admin', '{default_pw}')")
    conn.commit()
    conn.close()

def login(username, password):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    hashed_pw = hashlib.md5(password.encode()).hexdigest()
    
    # SQL Injection vulnerability via string formatting
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{hashed_pw}'"
    cursor.execute(query)
    user = cursor.fetchone()
    conn.close()
    
    if user:
        print("Login successful!")
        return True
    else:
        print("Invalid credentials.")
        return False

def ping_server(host):
    # Command Injection vulnerability via os.system
    os.system("ping -c 1 " + host)

if __name__ == "__main__":
    init_db()
    u = input("Username: ")
    p = input("Password: ")
    login(u, p)

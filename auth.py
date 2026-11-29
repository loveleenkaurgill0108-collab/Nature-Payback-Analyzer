import hashlib
import sqlite3
from database import get_connection

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def register_user(username, password):
    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute("INSERT INTO users (username, password) VALUES (?, ?)",
                    (username, hash_password(password)))
        conn.commit()
        return None  # Success
    except sqlite3.IntegrityError:
        return "Username already exists"
    except Exception as e:
        return f"Registration failed: {str(e)}"
    finally:
        conn.close()

def login_user(username, password):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM users WHERE username=? AND password=?",
                (username, hash_password(password)))
    result = cur.fetchone()
    conn.close()
    return result

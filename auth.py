
import sqlite3
from db import get_conn

def register():
    conn = get_conn()
    cursor = conn.cursor()
    while True:
        username = input("Choose a username: ").strip()
        password = input("Choose a password: ").strip()

        if not username or not password:
            print("Username and password cannot be empty.")
            continue

        try:
            cursor.execute("""
            INSERT INTO users (username, password)
            VALUES (?, ?)
            """, (username, password))
            conn.commit()
            print("Registration successful.")
            return cursor.lastrowid  # Return new user_id
        except sqlite3.IntegrityError:
            print("Username already exists. Try a different username.")

def login():
    conn = get_conn()
    cursor = conn.cursor()
    for attempt in range(3):  # Allow up to 3 attempts
        username = input("Username: ").strip()
        password = input("Password: ").strip()

        cursor.execute("""
        SELECT user_id FROM users WHERE username = ? AND password = ?
        """, (username, password))
        row = cursor.fetchone()

        if row:
            print("Login successful.")
            return row[0]  # Return user_id
        else:
            print("Invalid username or password. Try again.")
    print("Too many failed attempts. Returning to main menu.")
    return None


import sqlite3

def get_conn():
    return sqlite3.connect('employee_management.db')

def init_db(conn):
    cursor = conn.cursor()
    # Users Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        user_id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL
    )
    """)
    # Employees Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS employees (
        emp_id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        name TEXT NOT NULL,
        department TEXT,
        salary REAL,
        hire_date TEXT DEFAULT (DATE('now')),
        FOREIGN KEY (user_id) REFERENCES users(user_id)
    )
    """)
    conn.commit()

def add_employee(conn, user_id, name, department, salary):
    cursor = conn.cursor()
    cursor.execute("""
    INSERT INTO employees (user_id, name, department, salary)
    VALUES (?, ?, ?, ?)
    """, (user_id, name, department, salary))
    conn.commit()

def list_employees(conn, user_id):
    cursor = conn.cursor()
    cursor.execute("""
    SELECT emp_id, name, department, salary, hire_date
    FROM employees
    WHERE user_id = ?
    """, (user_id,))
    columns = [col[0] for col in cursor.description]
    return [dict(zip(columns, row)) for row in cursor.fetchall()]

def update_employee(conn, user_id, emp_id, name, department, salary):
    cursor = conn.cursor()
    cursor.execute("""
    UPDATE employees
    SET name = COALESCE(?, name),
        department = COALESCE(?, department),
        salary = COALESCE(?, salary)
    WHERE emp_id = ? AND user_id = ?
    """, (name, department, salary, emp_id, user_id))
    conn.commit()

def delete_employee(conn, user_id, emp_id):
    cursor = conn.cursor()
    cursor.execute("""
    DELETE FROM employees
    WHERE emp_id = ? AND user_id = ?
    """, (emp_id, user_id))
    conn.commit()
    return cursor.rowcount > 0

def search_employees(conn, user_id, search_value):
    cursor = conn.cursor()
    like_pattern = f"%{search_value}%"
    cursor.execute("""
    SELECT emp_id, name, department, salary, hire_date
    FROM employees
    WHERE user_id = ?
      AND (name LIKE ? OR department LIKE ?)
    """, (user_id, like_pattern, like_pattern))
    columns = [col[0] for col in cursor.description]
    return [dict(zip(columns, row)) for row in cursor.fetchall()]


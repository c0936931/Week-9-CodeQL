# Create a simple SQLite database with a users table and sample data.
# To test the database, run the Flask app in app.py and access:
# http://127.0.0.1:5000/user?id=1

import sqlite3

# Create database and connect
conn = sqlite3.connect('users.db')
cursor = conn.cursor()

# Create table
cursor.execute('''
CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    name TEXT,
    email TEXT
)
''')

# Insert sample data
cursor.execute("INSERT INTO users (name, email) VALUES ('Alice', 'alice@example.com')")
cursor.execute("INSERT INTO users (name, email) VALUES ('Bob', 'bob@example.com')")

# Commit and close
conn.commit()
conn.close()
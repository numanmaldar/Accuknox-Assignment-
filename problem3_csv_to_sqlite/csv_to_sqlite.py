import csv
import sqlite3

conn = sqlite3.connect("users.db")
cur = conn.cursor()
cur.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT UNIQUE)
""")

with open("users.csv", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f) # first row of the CSV is the header
    for row in reader:
        cur.execute("INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)",
                    (row["name"], row["email"]))

conn.commit()
print(cur.execute("SELECT COUNT(*) FROM users").fetchone()[0], "users in DB")
conn.close()

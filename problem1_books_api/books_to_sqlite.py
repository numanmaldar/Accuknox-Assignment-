import requests
import sqlite3

#Fetch Data
url = "https://openlibrary.org/search.json?q=python&limit=10"
response = requests.get(url, timeout=10)
data = response.json()

#Connect Database
conn = sqlite3.connect("books.db")
cur = conn.cursor()
cur.execute("""
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        author TEXT,
        year INTEGER )
""")

#Extract Field and Insert
for item in data["docs"]:
    title = item.get("title")
    authors = item.get("author_name", ["Unknown"])
    year = item.get("first_publish_year")
    cur.execute("INSERT INTO books (title, author, year) VALUES (?, ?, ?)", (title, authors[0], year))
conn.commit()

#Display
for row in cur.execute("SELECT title, author, year FROM books"):
    print(row)

conn.close()

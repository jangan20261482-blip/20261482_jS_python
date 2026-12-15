import sqlite3

conn = sqlite3.connect("school_1.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS student (
    id   INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    score INTEGER,
    address TEXT NOT NULL
 )
 """)


conn.commit()
conn.close()
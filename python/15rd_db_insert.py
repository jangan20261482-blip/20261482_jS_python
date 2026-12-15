import sqlite3

conn = sqlite3.connect("school_1.db")
cur = conn.cursor()

sql = "INSERT INTO student (name, score, address) VALUES (?, ?, ?)"

cur.execute(sql, ("김하늘", 89, "서울시"))

students = [
    ("이바다", 90, "서울시"),
    ("박구름", 77, "서울시"),
    ("이강산", 66, "서울시"),
    ("저하늘", 58, "오산시"),
]
cur.executemany(sql, students)

conn.commit()
conn.close()



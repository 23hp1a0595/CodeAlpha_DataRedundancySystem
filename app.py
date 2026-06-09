import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT UNIQUE
)
""")

conn.commit()

while True:
    name = input("Enter Name: ")

    try:
        cursor.execute(
            "INSERT INTO users(name) VALUES(?)",
            (name,)
        )

        conn.commit()
        print("Unique Data Added")

    except:
        print("Duplicate Data Found")
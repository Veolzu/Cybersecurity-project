import sqlite3
import os

def setup_db():
    os.remove("database.db")
    conn = sqlite3.connect("database.db")

    # 2. Read your schema.sql file and run all the SQL commands inside it
    with open("schema.sql", "r", encoding="utf-8") as f:
        conn.executescript(f.read())

    conn.commit()
    conn.close()

if __name__ == "__main__":
    setup_db()
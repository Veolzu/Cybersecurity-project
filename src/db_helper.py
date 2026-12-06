import sqlite3

# 1. Creates 'database.db' automatically if it does not exist

def setup_db():
    
    conn = sqlite3.connect("database.db")

    # 2. Read your schema.sql file and run all the SQL commands inside it
    with open("schema.sql", "r", encoding="utf-8") as f:
        conn.executescript(f.read())

    conn.commit()
    conn.close()

if __name__ == "__main__":
    setup_db()
from werkzeug.security import check_password_hash, generate_password_hash
import db
import sqlite3
import hashlib

def create_user(username, password):
    password_hash = hashlib.md5(bytes(password, 'utf-8')).digest()
    #password_hash = generate_password_hash(password)
    
    sql = "INSERT INTO users (username, password_hash) VALUES (?, ?)"
    try:
        db.execute(sql, [username, password_hash])
    except sqlite3.IntegrityError:
        return 0
    return 1

def check_login(username, password):
    sql = "SELECT id, password_hash FROM users WHERE username = ?"
    result = db.query(sql, [username])
    if len(result) == 1:
        user_id, password_hash = result[0]
        
        if hashlib.md5(bytes(password, 'utf-8')).digest() == password_hash:
            return user_id

        if check_password_hash(password_hash, password):
            return user_id

    return None

def get_user(user_id):
    sql = """SELECT id, username
             FROM users
             WHERE id = ?"""
    result = db.query(sql, [user_id])
    return result[0] if result else None

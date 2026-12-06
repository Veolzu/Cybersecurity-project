import db
import sqlite3

def get_ratings():
    sql = """ SELECT r.rating, r.content, r.user_id, u.username
    FROM ratings r, users u
    where u.id = r.user_id
    """
    ratings = []
    for query in db.query(sql):
        new_rating = [query[0], query[1], query[2], query[3]]
        ratings.append(new_rating)
    return ratings

def add_rating(content, rating, user_id):
    sql = """INSERT INTO ratings (content, rating, user_id)
             VALUES (?, ?, ?)"""
    try:
        db.execute(sql, [content, rating, user_id])
    except sqlite3.IntegrityError:
        return 0
    return 1


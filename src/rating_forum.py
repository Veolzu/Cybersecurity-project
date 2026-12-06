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


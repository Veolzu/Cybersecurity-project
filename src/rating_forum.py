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

def get_rating_by_user(user_id):
    sql = """ SELECT r.rating, r.content, r.user_id, u.username
    FROM ratings r, users u
    where u.id = r.user_id AND u.id = (?)
    """
    return db.query(sql, [user_id])

def remove_rating_by_user(user_id):
    sql = """ DELETE FROM ratings
    where user_id = (?)
    """
    try:
        db.execute(sql, [user_id])
    except sqlite3.IntegrityError:
        return 0
    return 1

def unsafe_search(keyword):
    sql = f""" SELECT r.rating, r.content, r.user_id, u.username
    FROM ratings r, users u
    where u.id = r.user_id AND r.content LIKE '%{keyword}%'
    """
    ratings = []
    for query in db.query(sql):
        new_rating = [query[0], query[1], query[2], query[3]]
        ratings.append(new_rating)
    return ratings

#unsafe query example: ' and 1=0 UNION SELECT u.id, u.username, u.password_hash, r.id FROM users u, ratings r--

def get_ratings_by_search(keyword):
    #return unsafe_search(keyword)

    sql = """ SELECT r.rating, r.content, r.user_id, u.username
    FROM ratings r, users u
    where u.id = r.user_id AND r.content LIKE '%' || ? || '%'
    """

    ratings = []
    for query in db.query(sql, [keyword]):
        new_rating = [query[0], query[1], query[2], query[3]]
        ratings.append(new_rating)
    return ratings
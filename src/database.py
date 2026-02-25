import sqlite3

db_name = "watched.db"

def get_connection():
    """Her request için veri tabanı yeniden oluşturulur."""
    return sqlite3.connect(db_name)

def get_ready():
    with get_connection() as conn:
        conn.execute("CREATE TABLE IF NOT EXISTS watched (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL, genre TEXT NOT NULL, year INTEGER, imdb REAL,img_path TEXT)")

def get_watched():
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM watched")
        izlediklerim = cursor.fetchall()
    return izlediklerim

#With kullandığında bağlantıyı kapamana gerek yok with bağlantıyı kendi otomatik kapatır.

def add(name, genre,year,imdb,img_path):
    with get_connection() as conn:
        conn.execute("INSERT INTO watched ( name, genre, year, imdb,img_path) VALUES (?,?,?,?,?)", (name, genre, year, imdb, img_path))

def delete(id):
    with get_connection() as conn:
        conn.execute("DELETE  FROM watched WHERE id = ?" ,(id,))



















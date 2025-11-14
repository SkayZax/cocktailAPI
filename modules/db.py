import sqlite3

# Connexion à la base de données
db_conn = sqlite3.connect('bdd.sql')

class DB:
    def __init__(self):
        cursor = db_conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS game(
            id TEXT PRIMARY KEY,
            idDrink INT NOT NULL,
            created TIMESTAMP NOT NULL,)
        """)
        db_conn.commit()
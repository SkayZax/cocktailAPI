import sqlite3
from datetime import datetime

# Connexion à la base de données
db_conn = sqlite3.connect('bdd.sql')

class DB:
    def __init__(self):
        cursor = db_conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS game(
            id TEXT PRIMARY KEY,
            idDrink INT NOT NULL,
            imageUrl TEXT NOT NULL,
            
            created TIMESTAMP NOT NULL)
        """)
        db_conn.commit()

    def game_id_exist(self, game_id: str) -> bool:
        cursor = db_conn.cursor()
        cursor.execute("SELECT 1 FROM game WHERE id = ?", (game_id,))
        return cursor.fetchone() is not None

    def add_game(self, game_id: str, id_drink: int):
        cursor = db_conn.cursor()
        cursor.execute(
            "INSERT INTO game (id, idDrink, created) VALUES (?, ?, ?)",
            (game_id, id_drink, datetime.now())
        )
        db_conn.commit()
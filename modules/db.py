import sqlite3
from datetime import datetime
import json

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
            nomCocktail TEXT NOT NULL,
            listeIngredients TEXT NOT NULL,
            created TIMESTAMP NOT NULL,
            started TIMESTAMP DEFAULT 0)
        """)
        db_conn.commit()

    def game_id_exist(self, game_id: str) -> bool:
        cursor = db_conn.cursor()
        cursor.execute("SELECT 1 FROM game WHERE id = ?", (game_id,))
        return cursor.fetchone() is not None

    def game_start(self, game_id: str) -> bool:
        cursor = db_conn.cursor()
        cursor.execute(
            "UPDATE game SET started = ? WHERE id = ?",
            (datetime.now(), game_id)
        )
        db_conn.commit()
        return True

    def game_info(self, game_id: str) -> dict | None:
        cursor = db_conn.cursor()
        cursor.execute(
            "SELECT id, idDrink, imageUrl, nomCocktail, created, started FROM game WHERE id = ?",
            (game_id,)
        )
        result = cursor.fetchone()
        id_, idDrink, imageUrl, nomCocktail, created, started = result
        return {
            "id": id_,
            "imageUrl": imageUrl,
            "created": created,
            "started": started
        }

    def add_game(self, game_id: str, id_drink: int, image_url: str, nom_cocktail: str, liste_ingredients: list):
        cursor = db_conn.cursor()
        # Conversion de liste d'ingrédients
        liste_ingredients_json = json.dumps(liste_ingredients)
        cursor.execute(
            "INSERT INTO game (id, idDrink, imageUrl, nomCocktail, listeIngredients, created) VALUES (?, ?, ?, ?, ?, ?)",
            (game_id, id_drink, image_url, nom_cocktail, liste_ingredients_json, datetime.now())
        )
        db_conn.commit()
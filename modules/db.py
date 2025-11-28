import sqlite3
from datetime import datetime
import json
from flask import g

# Connexion à la base de données
DATABASE = 'bdd.sql'
def get_db():
    if 'db' not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row
    return g.db

def close_db(e=None):
    db = g.pop('db', None)
    if db is not None:
        db.close()

class DB:
    def __init__(self):
        db = get_db()
        cursor = db.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS game(
                id TEXT PRIMARY KEY,
                idDrink INT NOT NULL,
                imageUrl TEXT NOT NULL,
                nomCocktail TEXT NOT NULL,
                listeIngredients TEXT NOT NULL,
                created TIMESTAMP NOT NULL,
                started TIMESTAMP DEFAULT 0
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS ingredients (
                id INTEGER PRIMARY KEY,
                liste TEXT NOT NULL
           )
       """)
        db.commit()

    def set_ingredients_list(self, ingredients: list[str]) -> bool:
        cursor = get_db().cursor()
        ingredients_json = json.dumps(ingredients)  # <-- conversion JSON
        cursor.execute(
            """INSERT OR REPLACE INTO ingredients(id, liste) VALUES (0, ?)""",
            (ingredients_json,)
        )
        get_db().commit()
        return True

    def get_ingredients(self) -> list[str]:
        cursor = get_db().cursor()
        cursor.execute("SELECT liste FROM ingredients WHERE id = 0")
        row = cursor.fetchone()
        if row is None:
            return []
        return json.loads(row["liste"])

    def if_game_id_exist(self, game_id: str) -> bool:
        cursor = get_db().cursor()
        cursor.execute("SELECT 1 FROM game WHERE id = ?", (game_id,))
        return cursor.fetchone() is not None

    def set_game_start(self, game_id: str) -> bool:
        cursor = get_db().cursor()
        cursor.execute(
            "UPDATE game SET started = ? WHERE id = ?",
            (datetime.now(), game_id)
        )
        get_db().commit()
        return True

    def get_game_ingredients(self, game_id: str):
        cursor = get_db().cursor()
        cursor.execute("SELECT listeIngredients FROM game WHERE id = ?", (game_id,))
        row = cursor.fetchone()
        if row is None:
            return None
        return json.loads(row["listeIngredients"])

    def get_game_info(self, game_id: str) -> dict | None:
        cursor = get_db().cursor()
        cursor.execute(
            "SELECT id, idDrink, imageUrl, created, started FROM game WHERE id = ?",
            (game_id,)
        )
        result = cursor.fetchone()
        if result is None:
            return None
        return {
            "id": result["id"],
            "imageUrl": result["imageUrl"],
            "created": result["created"],
            "started": result["started"]
        }

    def create_game(self, game_id: str, id_drink: int, image_url: str, nom_cocktail: str, liste_ingredients: list):
        cursor = get_db().cursor()
        liste_ingredients_json = json.dumps(liste_ingredients)
        cursor.execute(
            "INSERT INTO game (id, idDrink, imageUrl, nomCocktail, listeIngredients, created) VALUES (?, ?, ?, ?, ?, ?)",
            (game_id, id_drink, image_url, nom_cocktail, liste_ingredients_json, datetime.now())
        )
        get_db().commit()
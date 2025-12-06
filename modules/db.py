import sqlite3
from datetime import datetime
import json
from flask import g

# Connexion à la base de données
DATABASE = 'bdd.db'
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
                started TIMESTAMP DEFAULT 0,
                tentatives INT DEFAULT 0,
                reponses TEXT DEFAULT '[]'
            )
        """)
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS scoreboard(
            id TEXT PRIMARY KEY,
            score INT NOT NULL,
            username TEXT NOT NULL,
            cocktail TEXT NOT NULL,
            created TIMESTAMP NOT NULL
        )
        """)
        db.commit()

    def get_scoreboard(self, limit: int = 10) -> list[dict]:
        """Récupère le top scores, par défaut les 10 meilleurs"""
        cursor = get_db().cursor()
        cursor.execute(
            "SELECT * FROM scoreboard ORDER BY score DESC, created ASC LIMIT ?",
            (limit,)
        )
        rows = cursor.fetchall()
        return [dict(row) for row in rows]

    def create_score(self, score_id: str, score: int, username: str, cocktail: str):
        cursor = get_db().cursor()
        cursor.execute(
            "INSERT INTO scoreboard (id, score, username, cocktail, created) VALUES (?, ?, ?, ?, ?)",
            (score_id, score, username, cocktail, datetime.now())
        )
        get_db().commit()

    def increment_tentatives(self, game_id: str):
        cursor = get_db().cursor()
        cursor.execute(
            "UPDATE game SET tentatives = tentatives + 1 WHERE id = ?",
            (game_id,)
        )
        get_db().commit()

    def is_finished(self, game_id: str) -> bool:
        ingredients = set(self.get_game_ingredients(game_id))
        found = set(self.get_found_ingredients(game_id))
        return ingredients <= found

    def get_tentatives(self, game_id: str) -> int:
        cursor = get_db().cursor()
        cursor.execute("SELECT tentatives FROM game WHERE id = ?", (game_id,))
        row = cursor.fetchone()
        return row["tentatives"] if row else 0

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

    def get_found_ingredients(self, game_id: str) -> list:
        cursor = get_db().cursor()
        cursor.execute("SELECT reponses FROM game WHERE id = ?", (game_id,))
        row = cursor.fetchone()
        return json.loads(row["reponses"]) if row else []

    def add_found_ingredient(self, game_id: str, ingredient: str):
        reponses = self.get_found_ingredients(game_id)
        if ingredient not in reponses:
            reponses.append(ingredient)
            cursor = get_db().cursor()
            cursor.execute("UPDATE game SET reponses = ? WHERE id = ?", (json.dumps(reponses), game_id))
            get_db().commit()

    def get_game_info(self, game_id: str) -> dict | None:
        cursor = get_db().cursor()
        cursor.execute("SELECT * FROM game WHERE id = ?", (game_id,))
        row = cursor.fetchone()
        if row:
            return dict(row)
        return None

    def create_game(self, game_id: str, id_drink: int, image_url: str, nom_cocktail: str, liste_ingredients: list):
        cursor = get_db().cursor()
        liste_ingredients_json = json.dumps(liste_ingredients)
        cursor.execute(
            "INSERT INTO game (id, idDrink, imageUrl, nomCocktail, listeIngredients, created) VALUES (?, ?, ?, ?, ?, ?)",
            (game_id, id_drink, image_url, nom_cocktail, liste_ingredients_json, datetime.now())
        )
        get_db().commit()
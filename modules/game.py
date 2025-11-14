from modules.db import DB
from uuid import uuid4
from api.CocktailAPI import CocktailAPI

# Base de données
db_conn = DB()

# API
cocktail_api = CocktailAPI()

class Game:
    def __init__(self):
        pass

    def start(self) -> dict:
        """Création d'une partie"""
        # Création d'un uid
        uid = str(uuid4())
        while db_conn.game_id_exist(uid) is True:
            uid = str(uuid4())

        # Récupération d'un cocktail au hasard
        cocktail_json = cocktail_api.getrandomcocktail()
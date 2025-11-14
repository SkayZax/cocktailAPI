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

    def info(self, game_id) -> dict | None:
        """Récupère les informations sur la partie en cours"""
        if db_conn.game_id_exist(game_id):
            return db_conn.game_info(game_id)
        return None

    def start(self, game_id) -> bool:
        """Lance une partie"""
        if db_conn.game_id_exist(game_id):
            if db_conn.game_start(game_id):
                return True
        return False

    def create(self) -> dict:
        """Création d'une partie"""
        # Création d'un uid
        uid = str(uuid4())
        while db_conn.game_id_exist(uid) is True:
            uid = str(uuid4())

        # Récupération cocktail au hasard
        cocktail_json = cocktail_api.getrandomcocktail()

        # Parse les informations
        id_cocktail = cocktail_api.getidfromjson(cocktail_json)
        image_cocktail = cocktail_api.getimagefromjson(cocktail_json)
        nom_cocktail = cocktail_api.getnomfromjson(cocktail_json)
        liste_ingredients = cocktail_api.getingredientsfromjson(cocktail_json)

        # Insertion en BD
        db_conn.add_game(
            game_id=uid,
            id_drink=id_cocktail,
            image_url=image_cocktail,
            nom_cocktail=nom_cocktail,
            liste_ingredients=liste_ingredients
        )

        return {'gameId':uid}
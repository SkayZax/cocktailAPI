from typing import Any

from flask import jsonify

from modules.db import DB
from uuid import uuid4
from api.CocktailAPI import CocktailAPI

# API
cocktail_api = CocktailAPI()

class Game:
    def __init__(self):
        self.json_ingredients = cocktail_api.get_liste_ingredients()

    def get_json_ingredients(self):
        return jsonify(self.json_ingredients)

    def answer(self, game_id, ingredient_name) -> bool | Any:
        # BD
        bd = DB()
        if ingredient_name:
            return ingredient_name in bd.get_game_ingredients(game_id)
        return False

    def info(self, game_id) -> dict | None:
        # BD
        bd = DB()
        """Récupère les informations sur la partie en cours"""
        if bd.if_game_id_exist(game_id):
            info = bd.get_game_info(game_id)
            if info['started']!=0:
                return info
        return None

    def start(self, game_id) -> bool:
        # BD
        bd = DB()
        """Lance une partie"""
        if bd.if_game_id_exist(game_id):
            if bd.set_game_start(game_id):
                return True
        return False

    def create(self) -> dict:
        # BD
        bd = DB()
        """Création d'une partie"""
        # Création d'un uid
        uid = str(uuid4())
        while bd.if_game_id_exist(uid) is True:
            uid = str(uuid4())

        # Récupération cocktail au hasard
        cocktail_json = cocktail_api.getrandomcocktail()

        # Parse les informations
        id_cocktail = cocktail_api.getidfromjson(cocktail_json)
        image_cocktail = cocktail_api.getimagefromjson(cocktail_json)
        nom_cocktail = cocktail_api.getnomfromjson(cocktail_json)
        liste_ingredients = cocktail_api.getingredientsfromjson(cocktail_json)

        # Insertion en BD
        bd.create_game(
            game_id=uid,
            id_drink=id_cocktail,
            image_url=image_cocktail,
            nom_cocktail=nom_cocktail,
            liste_ingredients=liste_ingredients
        )

        return {'gameId':uid}
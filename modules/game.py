from modules.db import DB
from uuid import uuid4
from api.CocktailAPI import CocktailAPI

# API
cocktail_api = CocktailAPI()

class Game:
    def __init__(self):
        self.json_ingredients = cocktail_api.get_liste_ingredients()

    def get_json_ingredients(self):
        return self.json_ingredients

    def answer(self, game_id: str, ingredient_name: str) -> bool:
        """Vérifie une réponse et met à jour tentatives et ingrédients trouvés"""
        if not ingredient_name:
            return False

        bd = DB()
        bd.increment_tentatives(game_id)
        liste_game_ingredients = []
        for ingredient in bd.get_game_ingredients(game_id):
            liste_game_ingredients.append(str(ingredient).lower())

        if ingredient_name.lower() in liste_game_ingredients:
            bd.add_found_ingredient(game_id, ingredient_name)
            return True
        return False

    def calculate_score(self, game_id: str) -> int:
        """Calcule le score final"""
        bd = DB()
        ingredients = bd.get_found_ingredients(game_id)
        tentatives = bd.get_tentatives(game_id)
        if tentatives == 0:
            return 0

        nb_point_bonne = 200
        nb_point_fausse = -15

        bonnes = len(ingredients)
        mauvaises = tentatives - bonnes

        score = bonnes * nb_point_bonne + mauvaises * nb_point_fausse

        score = max(score, 0)

        return score

    def is_finished(self, game_id: str) -> bool:
        """Retourne True si tous les ingrédients ont été trouvés, sans se soucier de la casse ou des espaces"""
        db = DB()
        ingredients = db.get_game_ingredients(game_id)
        ingrediens_final = []
        reponses = db.get_found_ingredients(game_id)

        for ingredient_name in ingredients:
            if ingredient_name!=None:
                ingrediens_final.append(ingredient_name)
        return len(reponses)==len(ingrediens_final)

    def info(self, game_id: str) -> dict | None:
        """Récupère les informations sur la partie"""
        bd = DB()
        info = bd.get_game_info(game_id)
        if info and info['started'] != 0:
            # Ajouter tentatives et réponses trouvées
            info['tentatives'] = bd.get_tentatives(game_id)
            info['found_ingredients'] = bd.get_found_ingredients(game_id)
            return info
        return None

    def add_score(self, game_id: str, pseudo: str):
        """Ajoute automatiquement le score d'une partie au scoreboard"""
        bd = DB()
        score = self.calculate_score(game_id)
        info = bd.get_game_info(game_id)
        cocktail_name = info['nomCocktail'] if info else "Cocktail inconnu"

        bd.create_score(
            score_id=str(uuid4()),
            score=score,
            username=pseudo,
            cocktail=cocktail_name
        )

    def get_scoreboard(self) -> list[dict]:
        db = DB()
        return db.get_scoreboard()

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
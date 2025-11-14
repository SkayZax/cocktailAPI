import requests


class CocktailAPI:
    def __init__(self):
        self.url_api = "https://thecocktaildb.com/api/json/v1/1/"

    def getrandomcocktail(self) -> dict:
        result = requests.get(self.url_api+"random.php")
        return result.json()

    def getimagefromjson(self, cocktail_json: dict) -> str:
        return cocktail_json["drinks"][0]["strDrinkThumb"]

    def getnomfromjson(self,cocktail_json:dict)-> str:
        return cocktail_json["drinks"][0]["strDrink"]

    def getidfromjson(self, cocktail_json: dict) -> int:
        return cocktail_json["drinks"][0]["idDrink"]

    def getingredientsfromjson(self, cocktail_json: dict):
        nb_ingredients = 15
        liste_ingredients = []
        for i in range(nb_ingredients):
            if cocktail_json["drinks"][0][f"strIngredient{i+1}"] != "null":
                liste_ingredients.append(cocktail_json["drinks"][0][f"strIngredient{i+1}"])
        return liste_ingredients
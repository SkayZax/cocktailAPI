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

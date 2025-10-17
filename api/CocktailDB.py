import requests


class CocktailDB:
    def __init__(self):
        self.url_api = "https://thecocktaildb.com/api/json/v1/1/"

    def getrandomcocktail(self) -> dict:
        result = requests.get(self.url_api+"random.php")
        return result.json()
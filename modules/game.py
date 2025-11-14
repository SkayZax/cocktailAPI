from modules.db import DB
from uuid import uuid4

# Base de données
db_conn = DB()

class Game:
    def __init__(self):
        pass

    def start(self) -> dict:
        """Création d'une partie"""

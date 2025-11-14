from flask import Flask, jsonify, request, make_response
from modules.db import close_db

# Game
from modules.game import Game
GAME = Game()

# Flask
app = Flask(__name__)

@app.route('/')
def hello_world():
    return 'Hello World!'

@app.teardown_appcontext
def teardown_db(exception):
    close_db(exception)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
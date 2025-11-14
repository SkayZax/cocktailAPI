from flask import Flask, jsonify

# Game
from modules.game import Game
GAME = Game()

# Flask
app = Flask(__name__)

@app.route('/')
def hello_world():
    return 'Hello World!'

@app.route('/api/game/start', methods=['GET'])
def api_game_start():
    return jsonify(GAME.start())

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
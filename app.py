from flask import Flask, jsonify, request, make_response

# Game
from modules.game import Game
GAME = Game()

# Flask
app = Flask(__name__)

@app.route('/')
def hello_world():
    return 'Hello World!'

@app.route('/api/game/create', methods=['GET'])
def api_game_create():
    return jsonify(GAME.create())

@app.route('/api/game/start', methods=['POST'])
def api_game_start():
    data = request.get_json()
    if "game_id" in data.keys() and data["game_id"] != None:
        if GAME.start(game_id=data["game_id"]):
            return make_response("Game started", 200)
    return make_response("Failed to start game", 500)

@app.route('/api/game/info', methods=['GET'])
def api_game_info():
    data = request.get_json()
    if "game_id" in data.keys() and data["game_id"] != None:
        info = GAME.info(game_id=data["game_id"])
        if info:
            return make_response(jsonify(info), 200)
    return make_response("Failed to start game", 500)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
import random
from flask import Flask, jsonify, render_template, request
from flask_wtf import FlaskForm
from wtforms import StringField
from wtforms.validators import DataRequired

# Game / DB
from modules.game import Game
from modules.db import close_db

GAME_manager = Game()

app = Flask(__name__)
app.secret_key = random.randbytes(32)

# Fermer la DB à la fin de chaque requête
@app.teardown_appcontext
def teardown_db(exception):
    close_db(exception)

@app.route('/', methods=['GET'])
def index():
    return render_template('quiz.html')

class CocktailForm(FlaskForm):
    postcode = StringField('postcode', validators=[DataRequired()])

@app.route('/game/lobby', methods=['GET'])
def game_lobby():
    new_game_id = GAME_manager.create()['gameId']
    return render_template('lobby.html',new_game_id=new_game_id)


@app.route('/game/create', methods=['GET', 'POST'])
def game_create():
    game_id = request.args.get('game_id')
    GAME_manager.start(game_id)
    data = GAME_manager.info(game_id)

    image_url = data['imageUrl']
    return render_template('game.html', image_url=image_url)

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    return render_template('signup.html')

@app.route('/login', methods=['GET', 'POST'])
def signup():
    return render_template('login.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
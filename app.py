import random
from datetime import datetime
from uuid import uuid4

from flask import Flask, jsonify, render_template, request, redirect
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

@app.route('/game/lobby', methods=['GET'])
def game_lobby():
    new_game_id = GAME_manager.create()['gameId']
    return render_template('lobby.html',new_game_id=new_game_id)


@app.route('/game/finished', methods=['GET'])
def game_finished():
    game_id = request.args.get('game_id')
    data = GAME_manager.info(game_id)
    score = GAME_manager.calculate_score(game_id)

    return render_template('finish.html',
        image_url=data['imageUrl'],
        tentatives=data['tentatives'],
        found_ingredients=data['found_ingredients'],
        liste_ingredients=GAME_manager.get_json_ingredients(),
        game_id=game_id,
        score=score,
        cocktail_name=data['nomCocktail'],
    )

@app.route('/game/answer', methods=['POST', 'GET'])
def game_answer():
    if request.method == 'GET':
        game_id = request.args.get('game_id')
        GAME_manager.start(game_id)
        data = GAME_manager.info(game_id)
        score = GAME_manager.calculate_score(game_id)

        print(data)

        return render_template(
            'game.html',
            image_url=data['imageUrl'],
            tentatives=data['tentatives'],
            found_ingredients=data['found_ingredients'],
            liste_ingredients=GAME_manager.get_json_ingredients(),
            game_id=game_id,
            score=score
        )

    if request.method == 'POST':
        if 'ingredient_name' in request.form.keys() and 'game_id' in request.form.keys():
            name_ing = request.form['ingredient_name']
            game_id = request.form['game_id']
            if name_ing is not None and game_id is not None:
                correct = GAME_manager.answer(game_id=game_id, ingredient_name=name_ing)
                finished = GAME_manager.is_finished(game_id)
                score = GAME_manager.calculate_score(game_id)
                data = GAME_manager.info(game_id)

                print(data)

                if finished and correct:
                    return redirect('/game/finished?game_id={}'.format(game_id))

                return render_template(
                    'game.html',
                    image_url=data['imageUrl'],
                    tentatives=data['tentatives'],
                    found_ingredients=data['found_ingredients'],
                    liste_ingredients=GAME_manager.get_json_ingredients(),
                    game_id=game_id,
                    correct=correct,
                    score=score
                )

@app.route('/game/create', methods=['GET'])
def game_create():
    game_id = request.args.get('game_id')
    GAME_manager.start(game_id)
    return redirect('/game/answer?game_id={}'.format(game_id), code=302)

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    return render_template('signup.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    return render_template('login.html')

@app.route('/scoreboard/add', methods=['POST'])
def add_score():
    pseudo = request.form.get('pseudo')
    game_id = request.form.get('game_id')
    if pseudo and game_id:
        GAME_manager.add_score(game_id, pseudo)
    return redirect('/scoreboard')

@app.route('/scoreboard', methods=['GET', 'POST'])
def scoreboard():
    liste_scores = GAME_manager.get_scoreboard()
    for item in liste_scores:
        dt = datetime.strptime(item['created'], "%Y-%m-%d %H:%M:%S.%f")
        item['created'] = dt.strftime("%d/%m/%Y %H:%M")

    return render_template('scoreboard.html', liste=liste_scores)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
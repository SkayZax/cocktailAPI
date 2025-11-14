import random
from flask import Flask, jsonify, render_template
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
def quiz():

    return render_template('quiz.html')

class CocktailForm(FlaskForm):
    postcode = StringField('postcode', validators=[DataRequired()])

@app.route('/game/lobby', methods=['GET'])
def lobby():
    new_game_id = GAME_manager.create()['gameId']
    return render_template('lobby.html',new_game_id=new_game_id)


@app.route('/game/create', methods=['GET', 'POST'])
def api_getrandomcocktail():

    data = {
        "drinks": [
            {
                "idDrink": "11112",
                "strDrink": "Bloody Maria",
                "strDrinkThumb": "https://www.thecocktaildb.com/images/media/drink/yz0j6z1504389461.jpg"
            }
        ]
    }
    
    cocktail = CocktailForm()
    cocktail_name = data['drinks'][0]['strDrink']
    image_url = data['drinks'][0]['strDrinkThumb']
    return render_template('game.html', image_url=image_url, cocktail_name=cocktail_name)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
import random
from flask import Flask, jsonify, render_template, request, session, redirect, url_for
from flask_wtf import FlaskForm
from wtforms import StringField
from wtforms.validators import DataRequired
from flask_babel import Babel, lazy_gettext as _, gettext as g

# Game / DB
from modules.game import Game
from modules.db import close_db

GAME_manager = Game()

app = Flask(__name__)
# Utilisation d'une clé secrète pour les sessions
app.secret_key = random.randbytes(32)

# Configuration Flask-Babel pour l'internationalisation
app.config['BABEL_DEFAULT_LOCALE'] = 'fr'
app.config['LANGUAGES'] = {
    'fr': 'Français',
    'en': 'English'
}

# Initialisation de Babel
babel = Babel(app)
# Attachement de la fonction de sélection de locale via init_app
babel.init_app(app, locale_selector=lambda: session.get('language', 'fr'))

# --- CORRECTION FINALE POUR LE TEMPLATE ---
# Ce bloc est crucial pour injecter l'objet 'babel' dans le contexte Jinja,
# permettant l'accès à {{ babel.locale }} dans les templates.
@app.context_processor
def inject_babel_variable():
    """Rend l'objet 'babel' disponible directement dans tous les templates pour accéder à babel.locale."""
    return dict(babel=babel)
# -----------------------------------------


# Route pour changer la langue et la stocker en session
@app.route('/set_language/<lang_code>')
def set_language(lang_code):
    if lang_code in app.config['LANGUAGES']:
        session['language'] = lang_code

    # Redirige l'utilisateur vers la page d'où il vient (request.referrer)
    return redirect(request.referrer or url_for('index'))


# Fermer la DB à la fin de chaque requête
@app.teardown_appcontext
def teardown_db(exception):
    close_db(exception)

@app.route('/', methods=['GET'])
def index():
    # Rendu du template. Si votre fichier est quiz.html, changez 'index.html' ici.
    return render_template('quiz.html')

class CocktailForm(FlaskForm):
    # Le libellé du champ est marqué pour la traduction
    postcode = StringField(_('Code Postal'), validators=[DataRequired()])

@app.route('/game/lobby', methods=['GET'])
def game_lobby():
    new_game_id = GAME_manager.create()['gameId']
    return render_template('lobby.html', new_game_id=new_game_id)

@app.route('/game/answer', methods=['POST'])
def game_answer():
    if 'ingredient_name' in request.form.keys() and 'game_id' in request.form.keys():
        name_ing = request.form['ingredient_name']
        game_id = request.form['game_id']
        if name_ing is not None and game_id is not None:
            return jsonify(GAME_manager.answer(game_id=game_id, ingredient_name=name_ing))
        else:
            # Texte d'erreur marqué pour la traduction
            return jsonify({'error': g('ingredient_name required')})
    else:
        # Texte d'erreur marqué pour la traduction
        return jsonify({'error': g('Vous devez fournir un ingredient_name dans le form')})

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
def login():
    return render_template('login.html')

@app.route('/scoreboard', methods=['GET', 'POST'])
def screboard():
    return render_template('scoreboard.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
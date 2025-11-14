import random

from flask import Flask, jsonify, render_template
from flask_wtf import FlaskForm
from wtforms import StringField
from wtforms.validators import DataRequired
app = Flask(__name__)
app.secret_key = random.randbytes(32)

@app.route('/')
def quiz():

    return render_template('quiz.html')
class CocktailForm(FlaskForm):
    postcode = StringField('postcode',validators=[DataRequired()])
@app.route('/api/getrandomcocktail')
def api_getrandomcocktail():
    data = {"drinks": [{"idDrink": "11112", "strDrink": "Bloody Maria", "strDrinkAlternate": None,
                        "strTags": "Breakfast,Brunch,Hangover", "strVideo": None, "strCategory": "Ordinary Drink",
                        "strIBA": None, "strAlcoholic": "Alcoholic", "strGlass": "Old-fashioned glass",
                        "strInstructions": "Shake all ingredients (except lemon slice) with cracked ice and strain into an old-fashioned glass over ice cubes. Add the slice of lemon and serve.",
                        "strInstructionsES": "Agitar todos los ingredientes (excepto la rodaja de lim\u00f3n) con hielo picado y colar en un vaso old-fashioned sobre cubitos de hielo. A\u00f1adir la rodaja de lim\u00f3n y servir.",
                        "strInstructionsDE": "Alle Zutaten (au\u00dfer Zitronenscheibe) mit zerkleinertem Eis sch\u00fctteln und \u00fcber Eisw\u00fcrfel in ein old-fashioned Glas seihen. Die Zitronenscheibe dazugeben und servieren.",
                        "strInstructionsFR": "Secouer tous les ingr\u00e9dients (sauf la tranche de citron) avec de la glace concass\u00e9e et filtrer dans un verre \u00e0 l'ancienne sur des gla\u00e7ons. Ajouter la tranche de citron et servir.",
                        "strInstructionsIT": "Shakerare tutti gli ingredienti (eccetto la fetta di limone) con ghiaccio tritato e filtrare in un bicchiere vecchio stile su cubetti di ghiaccio.Aggiungere la fetta di limone e servire.",
                        "strInstructionsZH-HANS": None, "strInstructionsZH-HANT": None,
                        "strDrinkThumb": "https:\/\/www.thecocktaildb.com\/images\/media\/drink\/yz0j6z1504389461.jpg",
                        "strIngredient1": "Tequila", "strIngredient2": "Tomato juice", "strIngredient3": "Lemon juice",
                        "strIngredient4": "Tabasco sauce", "strIngredient5": "Celery salt", "strIngredient6": "Lemon",
                        "strIngredient7": None, "strIngredient8": None, "strIngredient9": None, "strIngredient10": None,
                        "strIngredient11": None, "strIngredient12": None, "strIngredient13": None,
                        "strIngredient14": None, "strIngredient15": None, "strMeasure1": "1 oz ",
                        "strMeasure2": "2 oz ", "strMeasure3": "1 dash ", "strMeasure4": "1 dash ",
                        "strMeasure5": "1 dash ", "strMeasure6": "1 slice ", "strMeasure7": None, "strMeasure8": None,
                        "strMeasure9": None, "strMeasure10": None, "strMeasure11": None, "strMeasure12": None,
                        "strMeasure13": None, "strMeasure14": None, "strMeasure15": None, "strImageSource": None,
                        "strImageAttribution": None, "strCreativeCommonsConfirmed": "No",
                        "dateModified": "2017-09-02 22:57:41"}]}

    cocktail = CocktailForm()
    cocktail_name = data['drinks'][0]['strDrink']
    image_url = data['drinks'][0]['strDrinkThumb']
    return render_template('game.html', image_url=image_url, cocktail_name=cocktail_name)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
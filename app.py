from flask import Flask, jsonify

# API
from api.CocktailDB import CocktailDB
API_COCKTAIL_DB = CocktailDB()
app = Flask(__name__)

@app.route('/')
def hello_world():
    return 'Hello World!'

@app.route('/api/getrandomcocktail')
def api_getrandomcocktail():
    return jsonify(API_COCKTAIL_DB.getrandomcocktail())

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
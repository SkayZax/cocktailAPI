import requests
import time
import concurrent.futures

class CocktailAPI:
    def __init__(self):
        self.url_api = "https://thecocktaildb.com/api/json/v1/1/"

    def getrandomcocktail(self) -> dict:
        result = requests.get(self.url_api+"random.php")
        return result.json()

    def getimagefromjson(self, cocktail_json: dict) -> str:
        return cocktail_json["drinks"][0]["strDrinkThumb"]

    def getnomfromjson(self,cocktail_json:dict)-> str:
        return cocktail_json["drinks"][0]["strDrink"]

    def getidfromjson(self, cocktail_json: dict) -> int:
        return cocktail_json["drinks"][0]["idDrink"]

    def getingredientsfromjson(self, cocktail_json: dict):
        nb_ingredients = 15
        liste_ingredients = []
        for i in range(nb_ingredients):
            if cocktail_json["drinks"][0][f"strIngredient{i+1}"] != "null":
                liste_ingredients.append(cocktail_json["drinks"][0][f"strIngredient{i+1}"])
        return liste_ingredients

    def get_liste_ingredients(self):
        url = self.url_api + "lookup.php?iid="
        liste_ingredients = {}

        # /!\ DESACTIVER APRES LE DEV !!!!!!!!!
        liste_ingredients = {4: 'Tequila', 6: 'Absolut Kurant', 7: 'Absolut Peppar', 1: 'Vodka', 2: 'Gin', 8: 'Absolut Vodka', 5: 'Scotch', 3: 'Rum', 11: 'Aftershock', 12: 'Agave Syrup', 10: 'Aejo Rum', 14: 'Allspice', 13: 'Ale', 16: 'Almond Flavoring', 9: 'Advocaat', 17: 'Almond', 18: 'Amaretto', 21: 'Anis', 22: 'Anise', 24: 'Aperol', 20: 'Angostura Bitters', 23: 'Anisette', 19: 'Angelica Root', 25: 'Apfelkorn', 29: 'Apple Schnapps', 27: 'Apple Cider', 28: 'Apple Juice', 26: 'Apple Brandy', 30: 'Apple', 32: 'Apricot Brandy', 31: 'Applejack', 33: 'Apricot Nectar', 36: 'Asafoetida', 34: 'Apricot', 35: 'Aquavit', 39: 'Bacardi Limon', 40: 'Bacardi', 37: 'Añejo Rum', 45: 'Banana Rum', 44: 'Banana Liqueur', 46: 'Banana Syrup', 48: 'Barenjager', 47: 'Banana', 43: 'Baileys Irish Cream', 49: 'Basil', 54: 'Berries', 51: 'Beef Stock', 52: 'Beer', 53: 'Benedictine', 55: 'Bitter lemon', 56: 'Bitters', 58: 'Black Rum', 57: 'Black Pepper', 63: 'Blackcurrant Cordial', 59: 'Black Sambuca', 60: 'Blackberries', 64: 'Blackcurrant Schnapps', 62: 'Blackberry Schnapps', 61: 'Blackberry Brandy', 66: 'Blended Whiskey', 65: 'Blackcurrant Squash', 70: 'Blueberry Schnapps', 67: 'Blue Curacao', 68: 'Blue Maui', 71: 'Bourbon', 69: 'Blueberries', 74: 'Brandy', 79: 'Butter', 77: 'Brown Sugar', 80: 'Butterscotch Schnapps', 81: 'Cachaca', 84: 'Canadian Whisky', 88: 'Carbonated Soft Drink', 82: 'Calvados', 86: 'Cantaloupe', 87: 'Caramel Coloring', 83: 'Campari', 85: 'Candy', 89: 'Carbonated Water', 90: 'Cardamom', 93: 'Cayenne Pepper', 95: 'Celery', 94: 'Celery Salt', 96: 'Chambord Raspberry Liqueur', 97: 'Champagne', 99: 'Cherries', 100: 'Cherry Brandy', 104: 'Cherry Juice', 101: 'Cherry Cola', 102: 'Cherry Grenadine', 103: 'Cherry Heering', 105: 'Cherry Liqueur', 106: 'Cherry', 112: 'Chocolate Ice-cream', 114: 'Chocolate Milk', 116: 'Chocolate', 115: 'Chocolate Syrup', 113: 'Chocolate Liqueur', 120: 'Cider', 121: 'Cinnamon Schnapps', 126: 'Cloves', 124: 'Clamato Juice', 123: 'Citrus Vodka', 127: 'Club Soda', 122: 'Cinnamon', 128: 'Coca-Cola', 131: 'Cocoa Powder', 135: 'Coconut Rum', 133: 'Coconut Liqueur', 134: 'Coconut Milk', 130: 'Cocktail Onion', 132: 'Coconut Cream', 136: 'Coconut Syrup', 137: 'Coffee Brandy', 138: 'Coffee Liqueur', 141: 'Cognac', 139: 'Coffee', 142: 'Cointreau', 143: 'Cola', 144: 'Cold Water', 145: 'Condensed Milk', 147: 'Coriander', 149: 'Corn Syrup', 151: 'Cornstarch', 152: 'Corona', 156: 'Cranberry Liqueur', 154: 'Cranberries', 155: 'Cranberry Juice', 158: 'Cream of Coconut', 159: 'Cream Sherry', 157: 'Cranberry Vodka', 160: 'Cream Soda', 163: 'Creme De Banane', 162: 'Creme De Almond', 161: 'Cream', 164: 'Creme De Cacao', 167: 'Creme Fraiche', 165: 'Creme De Cassis', 168: 'Crown Royal', 166: 'Creme De Noyaux', 176: 'Daiquiri Mix', 171: 'Cucumber', 169: 'Crystal Light', 175: 'Cynar', 172: 'Cumin Powder', 174: 'Curacao', 173: 'Cumin Seed', 179: 'Dark Rum', 177: 'Dark Chocolate', 178: 'Dark Creme De Cacao', 180: 'Dark Soy Sauce', 181: 'Demerara Sugar', 186: 'Dr. Pepper', 188: 'Dried Oregano', 192: 'Egg White', 187: 'Drambuie', 191: 'Dubonnet Rouge', 189: 'Dry Vermouth', 190: 'Dubonnet Blanc', 195: 'Eggnog', 199: 'Erin Cream', 194: 'Egg', 193: 'Egg Yolk', 200: 'Espresso', 201: 'Everclear', 205: 'Fennel Seeds', 207: 'Firewater', 203: 'Fanta', 208: 'Flaked Almonds', 210: 'Food Coloring', 212: 'Frangelico', 215: 'Fresca', 211: 'Forbidden Fruit', 216: 'Fresh Basil', 217: 'Fresh Lemon Juice', 220: 'Fruit Juice', 224: 'Garlic Sauce', 221: 'Fruit Punch', 222: 'Fruit', 223: 'Galliano', 229: 'Ginger Beer', 226: 'Gatorade', 228: 'Ginger Ale', 231: 'Glycerine', 230: 'Ginger', 232: 'Godiva Liqueur', 233: 'Gold rum', 234: 'Gold Tequila', 235: 'Goldschlager', 237: 'Grain Alcohol', 240: 'Grape juice', 239: 'Granulated Sugar', 238: 'Grand Marnier', 241: 'Grape soda', 243: 'Grapes', 242: 'Grapefruit Juice', 245: 'Green Chartreuse', 248: 'Green Olives', 246: 'Green Creme de Menthe', 247: 'Green Ginger Wine', 250: 'Grenadine', 253: 'Guava juice', 252: 'Ground Ginger', 256: 'Half-and-half', 254: 'Guinness stout', 255: 'Guinness', 257: 'Hawaiian punch', 258: 'Hazelnut liqueur', 259: 'Heavy cream', 261: 'Hooch', 260: 'Honey', 264: 'Hot Chocolate', 265: 'Hot Damn', 270: 'Ice', 266: 'Hot Sauce', 268: 'Hpnotiq', 269: 'Ice-Cream', 271: 'Iced tea', 273: 'Irish Whiskey', 272: 'Irish cream', 276: 'Jello', 275: 'Jack Daniels', 277: 'Jelly', 278: 'Jagermeister', 280: 'Johnnie Walker', 279: 'Jim Beam', 282: 'Kahlua', 284: 'Kirschwasser', 285: 'Kiwi liqueur', 286: 'Kiwi', 283: 'Key Largo Schnapps', 287: 'Kool-Aid', 288: 'Kummel', 289: 'Lager', 294: 'Lemon Peel', 293: 'Lemon Juice', 295: 'Lemon soda', 296: 'Lemon vodka', 297: 'Lemon-lime soda', 298: 'lemon-lime', 300: 'Lemonade', 299: 'lemon', 303: 'Licorice Root', 304: 'Light Cream', 305: 'Light Rum', 309: 'Lime liqueur', 308: 'Lime Juice', 310: 'Lime Peel', 307: 'Lime juice cordial', 306: 'Lillet', 312: 'Lime', 311: 'Lime vodka', 313: 'Limeade', 314: 'Madeira', 317: 'Mandarin', 315: 'Malibu Rum', 318: 'Mandarine napoleon', 319: 'Mango', 320: 'Maple syrup', 321: 'Maraschino cherry juice', 322: 'Maraschino Cherry', 323: 'Maraschino Liqueur', 324: 'Margarita mix', 325: 'Marjoram leaves', 326: 'Marshmallows', 327: 'Maui', 331: 'Midori Melon Liqueur', 328: 'Melon Liqueur', 330: 'Mezcal', 329: 'Melon Vodka', 333: 'Milk', 332: 'Midori', 336: 'Mint syrup', 338: 'Mountain Dew', 337: 'Mint', 347: 'Olive', 344: 'Nutmeg', 346: 'Olive Oil', 348: 'Onion', 350: 'Orange Bitters', 351: 'Orange Curacao', 356: 'Orange Soda', 357: 'Orange spiral', 352: 'Orange Juice', 355: 'Orange rum', 354: 'Orange Peel', 353: 'Orange liqueur', 358: 'Orange vodka', 359: 'Orange', 361: 'Oreo cookie', 363: 'Ouzo', 364: 'Oyster Sauce', 362: 'Orgeat Syrup', 365: 'Papaya juice', 366: 'Papaya', 367: 'Parfait amour', 372: 'Passion fruit juice', 373: 'Passion fruit syrup', 374: 'Passoa', 377: 'Peach liqueur', 375: 'Peach brandy', 380: 'Peach Vodka', 376: 'Peach juice', 378: 'Peach Nectar', 379: 'Peach Schnapps', 381: 'Peach', 382: 'Peachtree schnapps', 383: 'Peanut Oil', 386: 'Pepper', 390: 'Pernod', 387: 'Peppermint extract', 389: 'Pepsi Cola', 388: 'Peppermint Schnapps', 391: 'Peychaud bitters', 392: 'Pina colada mix', 396: 'Pineapple-orange-banana juice', 397: 'Pineapple', 393: 'Pineapple Juice', 394: 'Pineapple rum', 395: 'Pineapple vodka', 398: 'Pink lemonade', 399: 'Pisang Ambon', 400: 'Pisco', 402: 'Plain Chocolate', 403: 'Plain Flour', 405: 'Plums', 406: 'Port', 412: 'Raisins', 409: 'Powdered Sugar', 411: 'Purple passion', 413: 'Raspberry cordial', 414: 'Raspberry Jam', 416: 'Raspberry Liqueur', 415: 'Raspberry Juice', 417: 'Raspberry schnapps', 419: 'Raspberry Vodka', 418: 'Raspberry syrup', 421: 'Red Chile Flakes', 422: 'Red Chili Flakes', 423: 'Red Hot Chili Flakes', 426: 'Rhubarb', 425: 'Red Wine', 427: 'Ricard', 429: 'Rock Salt', 430: 'Root beer schnapps', 431: 'Root beer', 432: 'Roses sweetened lime juice', 437: 'Sake', 436: 'Rye Whiskey', 433: 'Rosewater', 435: 'Rumple Minze', 440: 'Sambuca', 439: 'Salt', 444: 'Schweppes Russchian', 442: 'Schnapps', 441: 'Sarsaparilla', 443: 'Schweppes Lemon', 448: 'Sherbet', 449: 'Sherry', 453: 'Sloe Gin', 452: 'Sirup of roses', 455: 'Soda Water', 456: 'Sour Apple Pucker', 457: 'Sour Mix', 458: 'Southern Comfort', 460: 'Soy Sauce', 459: 'Soy Milk', 461: 'Soya Milk', 462: 'Soya Sauce', 464: 'Spiced Rum', 466: 'Sprite', 468: 'Squirt', 467: 'Squeezed Orange', 470: 'Strawberries', 472: 'Strawberry liqueur', 471: 'Strawberry juice', 474: 'Strawberry syrup', 473: 'Strawberry Schnapps', 478: 'Surge', 476: 'Sugar', 477: 'Sunny delight', 475: 'Sugar Syrup', 480: 'Sweet and Sour', 479: 'Swedish punsch', 481: 'Sweet Cream', 482: 'Sweet Vermouth', 485: 'Tawny port', 483: 'Tabasco Sauce', 486: 'Tea', 484: 'Tang', 488: 'Tequila rose', 487: 'Tennessee whiskey', 490: 'Tia Maria', 492: 'Tomato Juice', 494: 'Tomato', 497: 'Tonic Water', 498: 'Triple Sec', 500: 'Tuaca', 499: 'Tropicana', 502: 'Vanilla extract', 503: 'Vanilla Ice-Cream', 504: 'Vanilla liqueur', 506: 'Vanilla syrup', 505: 'Vanilla schnapps', 510: 'Vermouth', 508: 'Vanilla', 507: 'Vanilla vodka', 511: 'Vinegar', 513: 'Water', 514: 'Watermelon schnapps', 516: 'Whipping Cream', 515: 'Whipped Cream', 519: 'White chocolate liqueur', 520: 'White Creme de Menthe', 522: 'White port', 521: 'White grape juice', 524: 'White Vinegar', 526: 'Wild Turkey', 523: 'White Rum', 525: 'White Wine', 527: 'Wildberry schnapps', 528: 'Wine', 529: 'Worcestershire Sauce', 530: 'Wormwood', 534: 'Yukon Jack', 533: 'Yoghurt', 532: 'Yellow Chartreuse', 531: 'Yeast', 535: 'Zima', 537: 'Caramel Sauce', 538: 'Chocolate Sauce', 541: 'Mini-snickers bars', 539: 'Lillet Blanc', 540: 'Peach Bitters', 542: 'Prosecco', 544: 'Martini Rosso', 543: 'Salted Chocolate', 546: 'Martini Extra Dry', 545: 'Martini Bianco', 547: 'Fresh Lime Juice', 550: 'Habanero Peppers', 549: 'Rosemary', 548: 'Fresh Mint', 552: 'Elderflower cordial', 551: 'Ilegal Joven mezcal', 554: 'Creme de Violette', 553: 'Rosso Vermouth', 555: 'Cocchi Americano', 557: 'Dry Curacao', 558: 'Nocino', 556: 'White Vermouth', 559: 'Averna', 560: 'Ramazzotti', 561: 'Fernet-Branca', 562: 'Allspice Dram', 563: 'Falernum', 564: 'Singani', 566: 'Blackstrap rum', 565: 'Arrack', 567: 'Ginger Syrup', 568: 'Honey syrup', 570: 'Islay single malt Scotch', 569: 'Blended Scotch', 571: '151 proof rum', 572: '7-up', 574: 'Absolut citron', 573: 'Absinthe', 576: 'Olive Brine', 575: 'Creme de Mure', 577: 'Pineapple Syrup', 578: 'St. Germain', 579: 'Lavender', 600: 'Whiskey', 601: 'Whisky', 602: 'Pomegranate juice', 604: 'Chareau', 603: 'Watermelon', 605: 'Cinnamon Whisky', 606: 'Red Bull', 607: 'Diet Coke', 608: 'Rosemary Syrup', 609: 'Figs', 610: 'Thyme', 613: 'Amaro Montenegro', 612: 'Blood Orange', 611: 'Orange Slice', 614: 'Ruby Port', 615: 'Rose', 616: 'Tajin'}
        return liste_ingredients
        # /!\ DESACTIVER APRES LE DEV !!!!!!!!!

        def recuperer_un_ingredient(id_ingredient):
            try:
                time.sleep(1.5)
                response = requests.get(url+str(id_ingredient), timeout=10)
                if response.status_code == 200:
                    data = response.json()
                    if data['ingredients'] is not None:
                        ingredient_info = data['ingredients'][0]
                        nom_ingredient = ingredient_info['strIngredient']
                        return id_ingredient, nom_ingredient, True
                    else:
                        return id_ingredient, None, False
                elif response.status_code == 429:
                    print(f"⚠️ Trop rapide ! (429) sur l'ID {id_ingredient}")
                    return id_ingredient, None, False
                else:
                    return id_ingredient, None, False

            except Exception as e:
                print(f"⚠️ Erreur sur l'ID {id_ingredient}: {e}")
                return id_ingredient, None, False
        print("🚀 Démarrage de la récupération...")
        NOMBRE_DE_THREADS = 8
        with concurrent.futures.ThreadPoolExecutor(max_workers=NOMBRE_DE_THREADS) as executor:
            futures = {executor.submit(recuperer_un_ingredient, i): i for i in range(1, 617)}
            for future in concurrent.futures.as_completed(futures):
                id_ing, nom, trouve = future.result()
                if trouve:
                    liste_ingredients[id_ing] = nom
                    print(f"✅ Trouvé ID {id_ing}: {nom}")
        print(f"--- Récupération terminée ({len(liste_ingredients)} ingrédients) ---")
        print(liste_ingredients)
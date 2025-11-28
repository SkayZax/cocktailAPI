import requests
import concurrent.futures
import time
import sqlite3  # ✅ Import pour la base de données

base_url = "https://www.thecocktaildb.com/api/json/v1/1/lookup.php?iid="


def recuperer_un_ingredient(id_ingredient):
    try:
        time.sleep(0.5)

        url_complete = f"{base_url}{id_ingredient}"
        response = requests.get(url_complete, timeout=10)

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


mes_ingredients = {}

print("🚀 Démarrage de la récupération...")
NOMBRE_DE_THREADS = 5

with concurrent.futures.ThreadPoolExecutor(max_workers=NOMBRE_DE_THREADS) as executor:
    futures = {executor.submit(recuperer_un_ingredient, i): i for i in range(1, 617)}

    for future in concurrent.futures.as_completed(futures):
        id_ing, nom, trouve = future.result()
        if trouve:
            mes_ingredients[id_ing] = nom
            print(f"✅ Trouvé ID {id_ing}: {nom}")

print(f"--- Récupération terminée ({len(mes_ingredients)} ingrédients) ---")

print("💾 Enregistrement dans la base de données...")

try:
    conn = sqlite3.connect('ma_mixologie.db')
    cursor = conn.cursor()

    cursor.execute('''
                   CREATE TABLE IF NOT EXISTS ingredients
                   (
                       id
                       INTEGER
                       PRIMARY
                       KEY,
                       nom
                       TEXT
                       NOT
                       NULL
                   )
                   ''')


    liste_donnees = [(id_ing, nom) for id_ing, nom in mes_ingredients.items()]


    cursor.executemany('INSERT OR REPLACE INTO ingredients (id, nom) VALUES (?, ?)', liste_donnees)

    conn.commit()
    print("✅ Base de données mise à jour avec succès !")

except sqlite3.Error as error:
    print(f"❌ Erreur lors de l'enregistrement en BDD : {error}")

finally:
    if conn:
        conn.close()
        print("🔌 Connexion BDD fermée.")

## Documentation CockTail API - Endpoints

### 1. Lancer une partie

**URL :** `/api/game/start`  
**Méthode :** `POST`  
**Description :** Démarre une nouvelle partie de CockTail et renvoie un identifiant unique pour la partie.

**Request :**  
Aucun paramètre requis.

**Response :**  

```json
{
  "gameId": "abc123def456"
}
```

### 2. Récupérer un cocktail à deviner depuis un gameID

**URL :** `/api/game/get/image`  
**Méthode :** `GET`  
**Description :** Récupère l'image du cocktail à deviner avec le gameID.

**Request :**  
gameID: str

**Response :**  

```json
{
  "image": "https://..../.jpg"
}
```
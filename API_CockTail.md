
## Documentation CockTail API - Endpoints

### Création d'une partie

**URL :** `/api/game/create`  
**Méthode :** `GET`  
**Description :** Crée une nouvelle partie de CockTail et renvoie un identifiant unique pour la partie.

**Request :**  
Aucun paramètre requis.

**Response :**  

```json
{
  "gameId": "abc123def456"
}
```

### Lancer une partie

**URL :** `/api/game/start`  
**Méthode :** `POST`  
**Description :** Lance une partie.

**Request :**  
```json
{
  "gameId": "abc123def456"
}
```

**Response :**  
Aucune réponse.

### Récupérer les informations d'une partie depuis un gameID

**URL :** `/api/game/get/info`  
**Méthode :** `GET`  
**Description :** Récupère les informations concernant la partie avec le gameID. Il faut lancer la partie avant.

**Request :**  
```json
{
  "gameId": "abc123def456"
}
```

**Response :**  

```json
{
  "image": "https://..../.jpg"
}
```
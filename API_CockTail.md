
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

# 🧩 Le Projet - CockTail

## L'équipe
- Loïck Davi - Chef de projet / Scrum Master
- Hugo Cossart
- Mathis Poirier
- Luka Blanchard

---

## 🏁 Avant de commencer

- Regroupez-vous en groupe de **3 ou 4**  
- Choisissez un **nom d’équipe** *(soyez original, histoire d’éviter les doublons)*  
- Choisissez vos **rôles** *(autrement dit, qui est le Scrum Master ?)*  
- Le **Scrum Master** créera le **projet Flask** et invitera sur **GitLab** :
  - Son équipe
  - Et **El Hani Dino** (le prof – *le mec au tableau là 😄*)

---

## ⚙️ Mise en place du projet agile

La première séance servira en grande partie à organiser l’équipe :

- Qui fait quoi ?  
    Chacun peut être amené à travailler sur les différentes features. 
    Ceci permettra d'avancer plus vite dans le projet en s'entraîdant.
- Quel **workflow** utilisez-vous ?  
    Features Branch Workflow
- Quelle **gueule** doivent avoir vos commits ?  
    Description des modification de manière claire, peut-être détaillé.
- **Définition du Product Backlog**
    Chaque semaine / cours, nous fesons un point sur les différentes avancées et les prochains objectifs de dév.
- Assurez-vous que tout le monde a un **environnement de travail fonctionnel**  
    Fait.
---

## 💡 Base du projet

Lorsqu’un joueur commence sa partie :
1. Un **cocktail aléatoire** sera affiché.
2. L’utilisateur pourra **proposer des ingrédients**.
3. À chaque tentative, on lui indiquera :
   - ✅ *Vrai*
   - ❌ *Faux*  
   jusqu’à la bonne réponse.

Une fois terminé, on lui demandera :
- Son **nom**
- Et on enregistrera dans la base de données :
  - Son nom
  - Son score
  - L’objet à deviner

---

## ❓ Comment on fait ?

Je vous fournis une API listant **des dizaines de cocktails différents !**  
👉 [thecocktaildb.com](https://www.thecocktaildb.com)

Explorez l’API pour comprendre :
- Comment elle fonctionne  
- Quelles informations elle renvoie  

Pour le reste, vous avez globalement tout ce qu’il vous faut dans les **TPs précédents**.

---

## 🌟 Les features supplémentaires

Une fois la base solide, ajoutez des fonctionnalités pour **améliorer le site**.

🧠 Le choix et l’ordre des fonctionnalités sont **libres**, mais :
- Restez **cohérents et logiques**
- **Lisez toutes** les features avant de choisir

---

### ⚠️ À noter

- La liste des features **n’est pas exhaustive** ni classée par difficulté  
- Vous **n’avez pas besoin** de toutes les faire pour avoir une bonne note  
- Je préfère **la qualité à la quantité**  
- Certaines issues sont **trop dures ou trop longues**, évitez-les  
- C’est un **cours de Flask**, donc utilisez :
  - Des **modules Flask**
  - Des **librairies Python**
  - D’autres **frameworks** dès que possible  
- Tout faire "en brut" n’est **pas une bonne idée** et sera **mal vu**
- Et oui, il y a des fautes de grammaire... mais on est en info, pas en lettres 😅

---

## 🧱 Liste des features possibles

- **Page d’accueil :** Une page racine avec un menu présentant le site et donnant accès aux autres pages  
- **Cocktail multiple :** Possibilité d’avoir plusieurs listes d’ingrédients à deviner  
- **Mode de difficultés :** Choix de la difficulté (facile : image, nom, catégorie / dur : moins d’infos)  
- ### !ABSOLUMENT! **Style :** Ajouter du style avec un framework CSS de votre choix  
- ### !ABSOLUMENT! **Style ++ :** Une fois la feature "Style" faite, ajoutez animations et effets visuels  
- ### !ABSOLUMENT! **Mode nuit/jour :** Pour préserver la rétine du prof à 3h du matin 🌙  
- **Tableau des scores :** Consultable directement depuis le site  
- **Log in / Inscription :** Système de comptes pour garder les scores  
- ### !ABSOLUMENT! **Timer :** Pour éviter la triche ⏱️  
- **Thèmes :** Ex. thème “voitures” avec des objets liés  
- **Recette :** Afficher la recette avec des trous qui se remplissent quand on trouve les bons ingrédients  
- **Choix de pseudo stylé :** Comme dans les jeux d’arcade (3 lettres qui défilent haut/bas 🎮)  
- **Sonarqube :** Intégrer Sonarqube et justifier d’une bonne note  
- **Pylint :** Ajouter Pylint et justifier d’une bonne note également  
- ### !ABSOLUMENT! **Traduction :** Bouton FR/EN pour traduire le site  
- **Mode multi :** Jouer à plusieurs  
- ### !ABSOLUMENT! **Amener une bouteille d’eau au prof :** Parler 4h30, ça donne soif 💧🙏  
- **Bruitages :** Ajouter des sons sur certaines actions  
- ### !ABSOLUMENT! **Message de prévention :** Inciter à la responsabilité en cas de consommation  
- **Mode sans alcool :** Cocktails sans alcool uniquement  

---

💭 *Je suis à court d’idées, à vous d’en proposer d’autres si vous avez déjà tout fait ou une idée de génie...*
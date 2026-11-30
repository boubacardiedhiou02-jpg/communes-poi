# 🗺️ Communes-POI

### Application web de recherche et de visualisation des points d'intérêt des communes françaises

**Communes-POI** est une application web cartographique qui permet de rechercher une commune française, de visualiser sa localisation sur une carte interactive et de découvrir les différents points d'intérêt (POI) présents sur son territoire.

Le projet utilise les données ouvertes d'OpenStreetMap pour faciliter l'exploration géographique des communes et de leurs équipements.

---

## 🎯 Objectifs du projet

L'objectif de Communes-POI est de proposer un outil simple et interactif permettant de :

- Rechercher une commune française par son nom.
- Identifier la commune grâce aux données géographiques d'OpenStreetMap.
- Afficher sa localisation sur une carte interactive.
- Récupérer les points d'intérêt présents sur son territoire.
- Visualiser les différents POI sur une carte.
- Consulter les informations associées aux points d'intérêt.

## ✨ Fonctionnalités

### 🔎 Recherche de communes
- Recherche par nom de commune.
- Affichage de plusieurs résultats possibles.
- Sélection du résultat correspondant à la commune recherchée.
- Récupération des coordonnées géographiques et de l'identifiant OpenStreetMap.

### 🗺️ Cartographie interactive
- Affichage d'une carte interactive avec Leaflet.
- Localisation de la commune sélectionnée.
- Affichage des points d'intérêt sous forme de marqueurs.
- Consultation des informations des POI directement sur la carte.

### 📍 Récupération des points d'intérêt

L'application permet de récupérer différentes catégories de points d'intérêt, notamment :

- Restaurants et autres établissements de restauration.
- Commerces et boutiques.
- Établissements scolaires.
- Équipements de santé.
- Pharmacies et services médicaux.
- Parcs et espaces de loisirs.
- Sites touristiques et monuments.
- Équipements sportifs.
- Transports publics.
- Bureaux et services.

Les catégories dépendent des données disponibles dans OpenStreetMap.

## 🛠️ Technologies utilisées

| Technologie | Utilisation |
|---|---|
| Python | Langage principal |
| Flask | Développement du serveur web |
| HTML5 | Structure des pages |
| CSS3 | Mise en forme de l'interface |
| JavaScript | Interactivité |
| Leaflet | Cartographie interactive |
| OpenStreetMap | Données cartographiques |
| Nominatim | Recherche géographique des communes |
| Overpass API | Récupération des points d'intérêt |
| Git et GitHub | Gestion du code source |

## 📁 Structure du projet

```text
communes-poi/
│
├── app.py
├── requirements.txt
├── .gitignore
│
├── services/
│   ├── __init__.py
│   ├── geocoding.py
│   └── overpass.py
│
├── templates/
│   └── index.html
│
└── static/
    ├── css/
    │   └── style.css
    │
    └── js/
        └── map.js
```

## ⚙️ Installation et configuration

### 1. Cloner le dépôt GitHub

```bash
git clone https://github.com/boubacardiedhiou02-jpg/communes-poi.git
```

### 2. Accéder au dossier du projet

```bash
cd communes-poi
```

### 3. Créer un environnement virtuel

```bash
python -m venv venv
```

### 4. Activer l'environnement virtuel

Sous Windows PowerShell :

```powershell
.\venv\Scripts\Activate.ps1
```

Sous Linux ou macOS :

```bash
source venv/bin/activate
```

### 5. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 6. Lancer l'application

```bash
python app.py
```

### 7. Ouvrir l'application

Dans ton navigateur, accéder à :

```text
http://127.0.0.1:5000
```

## 🔌 API de l'application

L'application dispose de plusieurs routes permettant de communiquer avec le serveur Flask.

| Route | Méthode | Description |
|---|---|---|
| `/` | GET | Affiche l'application |
| `/api/health` | GET | Vérifie l'état du serveur |
| `/api/communes?nom=Strasbourg` | GET | Recherche une commune |
| `/api/poi?osm_id=71033&osm_type=relation` | GET | Récupère les POI d'une relation OSM |

## 🌍 Sources des données

Le projet repose sur plusieurs services et sources de données ouvertes :

- **OpenStreetMap** : données géographiques et points d'intérêt.
- **Nominatim** : recherche et géocodage des communes.
- **Overpass API** : interrogation des données OpenStreetMap.

Les données sont susceptibles d'évoluer selon les contributions de la communauté OpenStreetMap.

## ⚠️ Remarques importantes

- La récupération des points d'intérêt nécessite une relation administrative OpenStreetMap exploitable.
- Tous les résultats de recherche ne correspondent pas nécessairement à des communes.
- La qualité et l'exhaustivité des POI dépendent des données disponibles dans OpenStreetMap.
- Les services Nominatim et Overpass sont soumis à leurs propres conditions d'utilisation et limitations de requêtes.

## 🚀 Évolutions envisagées

Plusieurs améliorations pourront être intégrées progressivement :

- Ajout de filtres par catégorie de points d'intérêt.
- Recherche des POI par nom et par adresse.
- Affichage du nombre de POI par catégorie.
- Personnalisation des marqueurs cartographiques.
- Amélioration de l'interface utilisateur.
- Exportation des points d'intérêt au format CSV ou Excel.
- Ajout de statistiques géographiques par commune.
- Déploiement de l'application sur Internet.

## 👨‍💻 Auteur

**Boubacar Diédhiou**

Projet : [Communes-POI](https://github.com/boubacardiedhiou02-jpg/communes-poi)

GitHub : [boubacardiedhiou02-jpg](https://github.com/boubacardiedhiou02-jpg)

## 📄 Licence et attribution

Projet utilisant des données provenant d'OpenStreetMap.

Données © les contributeurs d'OpenStreetMap, disponibles sous licence [ODbL](https://www.openstreetmap.org/copyright).

---

⭐ **Merci de visiter le projet Communes-POI !**

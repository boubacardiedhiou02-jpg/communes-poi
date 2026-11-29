
from flask import Flask, request, jsonify
from services.geocoding import rechercher_commune
from services.overpass import recuperer_poi
import requests

app = Flask(__name__)


@app.route("/")
def accueil():
    return jsonify({
        "application": "Communes POI",
        "version": "1.0.0",
        "message": "Bienvenue sur l'API Communes POI",
        "routes": [
            "/api/health",
            "/api/communes?nom=Vendenheim",
            "/api/poi?osm_id=IDENTIFIANT&osm_type=relation"
        ]
    })


@app.route("/api/health")
def health():
    return jsonify({
        "status": "OK",
        "application": "Communes POI"
    })


@app.route("/api/communes")
def api_communes():
    nom = request.args.get("nom", "").strip()

    if not nom:
        return jsonify({
            "error": "Le paramètre nom est obligatoire."
        }), 400

    try:
        communes = rechercher_commune(nom)

        return jsonify({
            "success": True,
            "nombre": len(communes),
            "communes": communes
        })

    except requests.exceptions.RequestException as erreur:
        return jsonify({
            "error": "Impossible de contacter Nominatim.",
            "details": str(erreur)
        }), 502

    except ValueError as erreur:
        return jsonify({
            "error": str(erreur)
        }), 400


@app.route("/api/poi")
def api_poi():
    osm_id = request.args.get("osm_id")
    osm_type = request.args.get("osm_type", "relation")

    if not osm_id:
        return jsonify({
            "error": "Le paramètre osm_id est obligatoire."
        }), 400

    try:
        identifiant = int(osm_id)

        if identifiant <= 0:
            raise ValueError()

    except ValueError:
        return jsonify({
            "error": "L'identifiant OSM doit être un entier positif."
        }), 400

    try:
        poi = recuperer_poi(identifiant, osm_type)

        return jsonify({
            "success": True,
            "osm_id": identifiant,
            "osm_type": osm_type,
            "nombre": len(poi),
            "poi": poi
        })

    except requests.exceptions.RequestException as erreur:
        return jsonify({
            "error": "Impossible de contacter Overpass.",
            "details": str(erreur)
        }), 502

    except ValueError as erreur:
        return jsonify({
            "error": str(erreur)
        }), 400


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
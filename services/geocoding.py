
import requests

NOMINATIM_URL = "https://nominatim.openstreetmap.org/search"

HEADERS = {
    "User-Agent": "CommunesPOI/1.0 (application de recherche de POI)"
}


def rechercher_commune(commune):

    if not commune or not commune.strip():
        raise ValueError("Le nom de la commune est obligatoire.")

    params = {
        "q": commune.strip(),
        "countrycodes": "fr",
        "format": "jsonv2",
        "addressdetails": 1,
        "limit": 10,
        "featuretype": "city"
    }

    response = requests.get(
        NOMINATIM_URL,
        params=params,
        headers=HEADERS,
        timeout=30
    )

    response.raise_for_status()

    resultats = response.json()

    communes = []

    for resultat in resultats:

        adresse = resultat.get("address", {})

        nom_commune = (
            adresse.get("municipality")
            or adresse.get("city")
            or adresse.get("town")
            or adresse.get("village")
            or resultat.get("name")
        )

        communes.append({
            "nom": nom_commune,
            "latitude": float(resultat["lat"]),
            "longitude": float(resultat["lon"]),
            "osm_type": resultat.get("osm_type"),
            "osm_id": resultat.get("osm_id"),
            "display_name": resultat.get("display_name"),
            "adresse": adresse
        })

    return communes

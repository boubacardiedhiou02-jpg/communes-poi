
import requests

OVERPASS_URL = "https://overpass-api.de/api/interpreter"


def recuperer_poi(osm_id, osm_type="relation"):
    """
    Récupère les points d'intérêt dans une zone administrative.
    osm_id correspond à l'identifiant OSM de la commune.
    """

    # Les identifiants de relations, voies et nœuds
    # utilisent des espaces de numérotation différents.
    type_osm = {
        "relation": "relation",
        "way": "way",
        "node": "node"
    }

    if osm_type not in type_osm:
        raise ValueError("Type OSM non pris en charge.")

    requete = f"""
    [out:json][timeout:90];

    {osm_type}({int(osm_id)})->.commune;

    map_to_area .commune -> .zone;

    (
      nwr["amenity"](area.zone);
      nwr["tourism"](area.zone);
      nwr["leisure"](area.zone);
      nwr["shop"](area.zone);
      nwr["historic"](area.zone);
      nwr["office"](area.zone);
      nwr["healthcare"](area.zone);
      nwr["public_transport"](area.zone);
      nwr["sport"](area.zone);
    );

    out center tags;
    """

    response = requests.post(
        OVERPASS_URL,
        data={"data": requete},
        timeout=120
    )

    response.raise_for_status()

    data = response.json()

    return traiter_poi(data.get("elements", []))


def traiter_poi(elements):
    """
    Nettoie les données et extrait les coordonnées des POI.
    """

    resultats = []

    for element in elements:

        tags = element.get("tags", {})

        if element["type"] == "node":
            latitude = element.get("lat")
            longitude = element.get("lon")
        else:
            centre = element.get("center", {})
            latitude = centre.get("lat")
            longitude = centre.get("lon")

        if latitude is None or longitude is None:
            continue

        adresse = {
            "rue": tags.get("addr:street"),
            "numero": tags.get("addr:housenumber"),
            "code_postal": tags.get("addr:postcode"),
            "commune": tags.get("addr:city")
        }

        categorie = next(
            (
                categorie
                for categorie in [
                    "amenity",
                    "tourism",
                    "leisure",
                    "shop",
                    "historic",
                    "office",
                    "healthcare",
                    "public_transport",
                    "sport"
                ]
                if categorie in tags
            ),
            "autre"
        )

        resultats.append({
            "osm_id": element["id"],
            "osm_type": element["type"],
            "nom": tags.get("name", "Sans nom"),
            "categorie": categorie,
            "type": tags.get(categorie),
            "latitude": latitude,
            "longitude": longitude,
            "adresse": adresse,
            "tags": tags
        })

    return resultats

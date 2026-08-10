import yaml

class Site:
    """Représente un site technique (POP) TerangaNet."""
    def __init__(self, code, nom, latitude, longitude):
        self.code = code
        self.nom = nom
        self.latitude = float(latitude)
        self.longitude = float(longitude)

class Equipement:
    """Représente un équipement réseau hébergé sur un site."""
    def __init__(self, nom, type_eq, ip, site, statut, exterieur):
        self.nom = nom
        self.type = type_eq
        self.ip = ip
        self.site = site
        self.statut = statut
        self.exterieur = bool(exterieur)

def charger_inventaire(chemin_fichier="data/equipements.yaml"):
    """Charge le fichier YAML et retourne deux dictionnaires : sites et equipements."""
    try:
        with open(chemin_fichier, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f)
    except FileNotFoundError:
        print(f"Erreur : Fichier introuvable '{chemin_fichier}'")
        return {}, {}
    except yaml.YAMLError as e:
        print(f"Erreur de syntaxe YAML dans '{chemin_fichier}' : {e}")
        return {}, {}

    sites = {}
    for item in data.get("sites", []):
        site = Site(item["code"], item["nom"], item["latitude"], item["longitude"])
        sites[site.code] = site

    equipements = {}
    for item in data.get("equipements", []):
        eq = Equipement(
            nom=item["nom"],
            type_eq=item["type"],
            ip=item["ip"],
            site=item["site"],
            statut=item["statut"],
            exterieur=item["exterieur"]
        )
        equipements[eq.nom] = eq

    return sites, equipements
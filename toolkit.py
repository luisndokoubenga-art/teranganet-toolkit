import sys
from teranganet.inventaire import charger_inventaire

def main():
    if len(sys.argv) < 2:
        print("Usage: python toolkit.py <commande> [args]")
        print("Commandes: inventaire, show <nom>")
        sys.exit(1)

    commande = sys.argv[1]
    sites, equipements = charger_inventaire()

    # F1 : INVENTAIRE
    if commande == "inventaire":
        print(f"=== Inventaire TerangaNet\n{len(equipements)} équipements, {len(sites)} sites ===")
        for s in sites.values():
            print(f"\n{s.code} ({s.nom})")
            for eq in equipements.values():
                if eq.site == s.code:
                    print(f"  {eq.nom:<10} {eq.type:<15} {eq.ip:<12} {eq.statut}")

    # F2 : SHOW
    elif commande == "show":
        if len(sys.argv) < 3:
            print("Erreur : Veuillez spécifier un nom d'équipement.")
            sys.exit(1)
        nom_eq = sys.argv[2]
        if nom_eq not in equipements:
            print(f"Erreur : aucun équipement nommé '{nom_eq}' dans l'inventaire.")
            sys.exit(1)
            
        eq = equipements[nom_eq]
        site = sites.get(eq.site)
        print(f"{eq.nom}")
        print(f"  Type    : {eq.type}")
        if site:
            print(f"  Site    : {site.code} ({site.nom}) lat {site.latitude}, lon {site.longitude}")
        print(f"  IP      : {eq.ip}")
        print(f"  Statut  : {eq.statut}")
        print(f"  Exposé  : {'oui (équipement extérieur)' if eq.exterieur else 'non'}")
    else:
        print(f"Commande inconnue : '{commande}'")

if __name__ == "__main__":
    main()
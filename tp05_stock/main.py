"""TP 5 : suivi du stock d'une boutique."""

SEUIL_COMMANDE = 5
LARGEUR = 62

type Article = tuple[str, int, int]  # (nom, prix_unitaire, quantite)


#------------PARTIE A------------#
def creer_stock_initial() -> list[Article]:
    """Renvoie la liste des articles du stock de départ."""
    return [("cahier", 500, 40),
            ("Agenda", 2500, 12),
            ("Chemise", 1500, 4),
            ("Sacoche", 8000, 3),
            ("Ardoise", 300, 30)]


def afficher_stock(stock: list[Article]) -> None:
    """Affiche le stock : numéro, nom, prix, quantité et valeur de chaque article."""
    print(f"{'N°':<4}{'Nom':<24}{'Prix':>8}{'Qté':>6}{'Valeur':>12}")
    print("-" * LARGEUR)
    for numero, (nom, prix, quantite) in enumerate(stock, start=1):
        print(f"{numero:<4}{nom:<24}{prix:>8}{quantite:>6}{prix * quantite:>12}")


#----------------Partie B----------------------#
def valeur_totale(stock: list[Article]) -> int:
    """Renvoie la somme des valeurs (prix x quantité) de tous les articles."""
    total = 0
    for _, prix, quantite in stock:
        total += prix * quantite
    return total


def articles_a_commander(stock: list[Article], seuil: int) -> list[str]:
    """Renvoie les noms des articles dont la quantité est inférieure au seuil."""
    inf: list[str] = []
    for nom, _, quantite in stock:
        if quantite < seuil:
            inf.append(nom)
    return inf


def trier_par_valeur(stock: list[Article]) -> list[Article]:
    """Renvoie une nouvelle liste triée par valeur décroissante.

    Le stock reçu n'est pas modifié.
    """
    triee: list[Article] = sorted(stock, key=lambda article: article[1] * article[2], reverse=True)
    return triee


def chercher(stock: list[Article], nom: str) -> int | None:
    """Renvoie la position de l'article portant ce nom, ou None s'il est absent.

    La recherche ignore les majuscules.
    """
    for position, article in enumerate(stock):
        if article[0].lower() == nom.strip().lower():
            return position
    return None


#----------------Partie C----------------------#
def ajouter_article(stock: list[Article], article: Article) -> None:
    """Ajoute l'article au stock, sauf si un article du même nom existe déjà.

    Modifie la liste reçue.
    """
    if chercher(stock, article[0]) is None:
        stock.append(article)


def vendre(stock: list[Article], nom: str, quantite: int) -> bool:
    """Retire la quantité vendue de l'article et renvoie True.

    Renvoie False, sans rien modifier, si l'article est inconnu ou si la
    quantité est invalide ou supérieure au stock disponible.
    Modifie la liste reçue.
    """
    position = chercher(stock, nom)
    if position is None:
        return False
    nom_article, prix, disponible = stock[position]
    if quantite <= 0 or quantite > disponible:
        return False
    stock[position] = (nom_article, prix, disponible - quantite)
    return True


#----------------Partie D----------------------#
def main() -> None:
    """Affiche le menu et exécute les choix de l'utilisateur."""
    stock = creer_stock_initial()
    while True:
        print()
        print("1. Afficher le stock")
        print("2. Afficher le stock trié par valeur")
        print("3. Lister les articles à commander")
        print("4. Enregistrer une vente")
        print("5. Ajouter un article")
        print("0. Quitter")
        choix = input("Votre choix : ").strip()
        match choix:
            case "1":
                afficher_stock(stock)
                print(f"\nValeur totale du stock : {valeur_totale(stock)}")
            case "2":
                afficher_stock(trier_par_valeur(stock))
            case "3":
                noms = articles_a_commander(stock, SEUIL_COMMANDE)
                if noms:
                    print(f"Articles à commander (quantité < {SEUIL_COMMANDE}) :")
                    for nom in noms:
                        print(f"  - {nom}")
                else:
                    print("Aucun article à commander.")
            case "4":
                nom = input("Nom de l'article : ").strip()
                texte = input("Quantité vendue : ").strip()
                if not texte.isdigit():
                    print("La quantité doit être un nombre entier positif.")
                elif vendre(stock, nom, int(texte)):
                    print("Vente enregistrée.")
                else:
                    print("Vente impossible : article inconnu ou quantité insuffisante.")
            case "5":
                nom = input("Nom du nouvel article : ").strip()
                prix = input("Prix unitaire : ").strip()
                quantite = input("Quantité : ").strip()
                if not nom or not prix.isdigit() or not quantite.isdigit():
                    print("Saisie invalide : nom non vide, prix et quantité entiers.")
                elif chercher(stock, nom) is not None:
                    print("Cet article existe déjà.")
                else:
                    ajouter_article(stock, (nom, int(prix), int(quantite)))
                    print("Article ajouté.")
            case "0":
                print("Fin du programme.")
                break
            case _:
                print("Choix invalide : tapez 1, 2, 3, 4, 5 ou 0.")


if __name__ == "__main__":
    main()

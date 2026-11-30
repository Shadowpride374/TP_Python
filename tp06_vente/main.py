
"""TP 6 : Analyse des ventes d'une boutique"""

SEUIL_GROSSE_VENTE = 3000
LARGEUR = 50

type Vente = tuple[str, str, str, int, int]


def creer_ventes() -> list[Vente]:
    """Liste des ventes de la semaine."""
    ventes = [
        ("lundi", "Oumarou", "riz", 5, 600),
        ("lundi", "Mariama", "sucre", 2, 850),
        ("mardi", "Oumarou", "huile", 1, 1500),
        ("mardi", "Farida", "riz", 10, 600),
        ("mercredi", "Mariama", "riz", 3, 600),
        ("mercredi", "Oumarou", "sucre", 4, 850),
        ("jeudi", "Hamza", "lait", 6, 500),
        ("jeudi", "Farida", "huile", 2, 1500),
        ("vendredi", "Oumarou", "lait", 2, 500),
        ("vendredi", "Mariama", "huile", 1, 1500),
    ]
    return ventes


# Partie A : les dictionnaires

def chiffre_par_article(ventes: list[Vente]) -> dict[str, int]:
    totaux = {}

    for vente in ventes:
        article = vente[2]
        quantite = vente[3]
        prix = vente[4]

        if article not in totaux:
            totaux[article] = 0

        totaux[article] += quantite * prix

    return totaux


def chiffre_par_client(ventes: list[Vente]) -> dict[str, int]:
    totaux = {}

    for vente in ventes:
        client = vente[1]
        quantite = vente[3]
        prix = vente[4]

        if client not in totaux:
            totaux[client] = 0

        totaux[client] += quantite * prix

    return totaux


def articles_par_client(ventes: list[Vente]) -> dict[str, list[str]]:
    articles = {}

    for vente in ventes:
        client = vente[1]
        article = vente[2]

        if client not in articles:
            articles[client] = []

        articles[client].append(article)

    for client in articles:
        articles[client] = sorted(set(articles[client]))

    return articles


# Partie B : les ensembles

def clients_du_jour(ventes: list[Vente], jour: str) -> set[str]:
    clients = set()

    for vente in ventes:
        if vente[0] == jour:
            clients.add(vente[1])

    return clients


def clients_fideles(ventes: list[Vente], jours: list[str]) -> set[str]:
    fideles = set()

    for vente in ventes:
        fideles.add(vente[1])

    for jour in jours:
        fideles = fideles.intersection(clients_du_jour(ventes, jour))

    return fideles


# Partie C : trouver le meilleur client

def meilleur_client(ventes: list[Vente]) -> str:
    totaux = chiffre_par_client(ventes)
    meilleur = max(totaux, key=totaux.get)
    return meilleur


# Partie D : programme principal

def main() -> None:
    ventes = creer_ventes()

    print("=" * LARGEUR)
    print("Analyse des ventes de la semaine")
    print("=" * LARGEUR)

    print("\nChiffre d'affaires par article :")

    totaux = chiffre_par_article(ventes)
    classement = sorted(totaux.items(), key=lambda x: x[1], reverse=True)

    for article, montant in classement:
        print(f"  {article:<12}{montant:>10} FCFA")

    client = meilleur_client(ventes)
    depenses = chiffre_par_client(ventes)

    print(f"\nMeilleur client : {client} ({depenses[client]} FCFA)")

    print("\nArticles achetés par client :")

    articles = articles_par_client(ventes)

    for client, liste in articles.items():
        print(f"  {client:<10}: {', '.join(liste)}")

    fideles = clients_fideles(ventes, ["lundi", "mardi", "mercredi"])

    print("\nClients venus lundi, mardi et mercredi :",
          ", ".join(sorted(fideles)))

    # Quelques compréhensions de listes, ensembles et dictionnaires

    grosses_ventes = [
        vente for vente in ventes
        if vente[3] * vente[4] > SEUIL_GROSSE_VENTE
    ]

    articles_vendus = {vente[2] for vente in ventes}

    prix_par_article = {
        vente[2]: vente[4] for vente in ventes
    }

    print(f"\nVentes de plus de {SEUIL_GROSSE_VENTE} FCFA : {len(grosses_ventes)}")

    for vente in grosses_ventes:
        jour, client, article, quantite, prix = vente
        print(f"  {jour:<10}{client:<10}{article:<8}{quantite} x {prix}")

    print("Articles vendus :", ", ".join(sorted(articles_vendus)))
    print("Prix unitaires :", prix_par_article)


if __name__ == "__main__":
    main()

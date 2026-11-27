BOUTIQUE = "Slay & Glow up"
TAUX = 0.05

nom = " ".join(input("entrer le nom du client : \t").split()).title()
nom_article =input("entrer le nom de l'article: \t").upper()
prix_unitaire = int(input("entrer le prix unitaire de l'article: \t"))
nbre_article = int(input("entrer le nombre d'article acheté: \t"))

prix_brute = prix_unitaire * nbre_article
remise  = round(prix_brute * TAUX )#arrondi a l'entier

net = prix_brute - remise

print("="*36)
print (f"{BOUTIQUE:^36}")
print("="*36)
print("Client :",nom)
print("-"*36)
print(f"{'Article':<20} : {nom_article :>13}")
print(f"{'Prix unitaire':>20} : {prix_unitaire:>12,.0f}f".replace(","," "))
print(f"{'Quantité':>20} : {nbre_article:>13}")
print(f"{'Montant brute':>20} : {prix_brute :>12,.0f}f".replace(","," "))
print(f"{'remise (5%)':>20} : {remise:>12,.0f}f".replace(","," "))
print("-"*36)
print(f"{'Net a payer':>20} : {net:>12,.0f}f".replace(","," "))
print("="*36)
print(f"{'Jazakoumoullahou Khayran !':^36}")

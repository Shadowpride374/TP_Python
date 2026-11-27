montant = 0
nombre_art = 0
SEUIL_10 = 50000
SEUIL_5 = 20000
TAUX_10= 0.01
TAUX_5 = 0.05
while True:
    article = input(f"{'entrer le nom de l\'article':<10}")
    if not article : 
        break
    prix_unitaire = int(input(f"{'entrer le prix unitaire de l\'article'}"))
    quantite = int(input(f"{'entrer la quantité acheté'}"))
    if prix_unitaire <=0 or quantite <=0 : 
        print("erreur le prix unnitaire ou la quantité entrée n'est pas valide")
        continue
    nombre_art =+ 1
    print(f"{'Article':<10}{article}")
    print(f"{'Prix unitaire':<10}{prix_unitaire}")
    print(f"{'Quantité':<10}{quantite}")
    montant =+ (prix_unitaire * quantite)
    print(f"{'montant actuel':<10}{montant}")
if montant >= SEUIL_10 : 
    remise = montant * 0.1
elif montant >=SEUIL_5 : 
    remise = montant * 0.05
else :
    pass
net = montant - remise
paie= input("entrer le mode de paiement ( E : especes ; M : mobile ; C : crédit)").lower()
match paie:
    case e : 
        pass
    case m :
        
    case c:
        print(net," sera rajouté a votre dette")
    case _:
        print("erreur mode de paiement")

print("="*40)
print("Affichage")
print("NOmbre d'article : \t", nombre_art)
print("montant brut \t", montant)
print("")




    



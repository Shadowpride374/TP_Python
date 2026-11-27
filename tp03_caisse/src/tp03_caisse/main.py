montant = 0
nombre_art = 0
SEUIL_10 = 50000
SEUIL_5 = 20000
TAUX_10= 0.1
TAUX_5 = 0.05
while True:
    article = input("entrer le nom de l'article :\t")
    if not article : 
        break
    prix_unitaire = int(input("entrer le prix unitaire de l\'article\t"))
    quantite = int(input("entrer la quantité acheté\t"))
    if prix_unitaire <=0 or quantite <=0 : 
        print("erreur le prix unnitaire ou la quantité entrée n'est pas valide")
        continue
    nombre_art += 1
    prix_total = prix_unitaire * quantite 
    montant +=prix_total
    print(f"{'Article':<10}{article}")
    print(f"{'Prix unitaire':<10}{prix_unitaire}")
    print(f"{'Quantité':<10}{quantite}")
  
    print(f"{'montant actuel':<10}{montant}")
if nombre_art == 0 :
    print("Aucun article acheté")
else :
    if montant >= SEUIL_10 : 
        remise = montant * 0.1
    elif montant >=SEUIL_5 : 
        remise = montant * 0.05
    else :
        remise = 0
        net = montant - remise
        while True: 

            paie= input("entrer le mode de paiement ( E : especes ; M : mobile ; C : crédit)").lower()

            if paie in("e","m","c"):
                break
            print("Mode de paiement invalide, veuillez recommencer!!!")
        frais = 0
        match paie:
            case "e" : 
                pass
            case "m":
                frais = net * 0.01
                net +=frais
            case "c":
                print(net," sera rajouté a votre dette")
        print("="*45)
        print("=====RECAP DES ACHATS=======")
        print(f"{'Nombre articles':<20}{nombre_art:>15}")
        print(f"{'Montant brut':>20}{montant:>15.0f}")
        print(f"{'Remise':<20}{remise:>15.0f}")
        print(f"{'Frais':<20}{frais:>15.0f}")
        print(f"{'Net à payer':<20}{net:>15.0f}")




    



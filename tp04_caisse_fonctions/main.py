SEUIL_10 = 50000
SEUIL_5 = 20000
TAUX_10= 0.1
TAUX_5 = 0.05

#--------------PARTIE A-----------------#
def calculer_taux_remise(montant : int)->float : 
    if montant >= SEUIL_10 : 
        taux =TAUX_10
    elif montant >=SEUIL_5 : 
        taux = TAUX_5
    else :
        taux = 0
    return taux
def calculer_remise(montant: int) -> int:
    taux = calculer_taux_remise(montant)
    remise = montant * taux
    return remise

def calculer_frais(net: int, mode: str)-> int:

    frais = 0
    if mode =="M":
    
        frais = int(net * 0.01)
    return frais

def formater_montant(montant : int) -> str:
    return f"{montant:,}".replace(","," ")+  "f"

#---------PArtie B------------#
def saisir_entier_positif(message: str) -> int :
    while True : 
        entier = int(input (message))
        if entier > 0 :
            return entier
        else :
            print("vous avez entrer un montant invalide")
    return message

def saisir_mode_paiement() -> str :
    while True :
        mode = input("entrer le mode de paiement").upper()
        match mode :
            case "E":
                return "E"
            case "M":
                return "M"
            case "C":
                return "C"
            case _:
                print("entrer un mode de paiement correct")
def afficher_ligne(article: str, quantite: int, prix_unitaire: int) -> None:
    montant = quantite * prix_unitaire
    print(f"{'Article':<10}{article}")
    print(f"{'Prix unitaire':<10}{prix_unitaire}")
    print(f"{'Quantité':<10}{quantite}")
    print(f"{'Montant':<10}{montant}")
      
def  afficher_recapitulatif(nombre_art :int,montant : int, remise : int, frais : int ,net :int) -> None :
        print("="*45)
        print("=====RECAP DES ACHATS=======")
        print(f"{'Nombre articles':<20}{nombre_art:>15}")
        print(f"{'Montant brut':>20}{montant:>15.0f}")
        print(f"{'Remise':<20}{remise:>15.0f}")
        print(f"{'Frais':<20}{frais:>15.0f}")
        print(f"{'Net à payer':<20}{net:>15.0f}")
        print("="*45)
def main() -> None:
 
    nombre_art = 0
    montant = 0
 
    print("========== CAISSE ==========")
 
    while True:
        article = input("\nEntrer le nom de l'article (vide pour terminer) : ")
 
        if article == "":
            break
 
        prix_unitaire = saisir_entier_positif(
            "Entrer le prix unitaire : "
        )
 
        quantite = saisir_entier_positif(
            "Entrer la quantité : "
        )
 
        afficher_ligne(article, quantite, prix_unitaire)
 
        montant += prix_unitaire * quantite
        nombre_art += 1
 
    if nombre_art == 0:
        print("Aucun article enregistré.")
        return
 
    remise = calculer_remise(montant)
    net = montant - remise
 
    mode = saisir_mode_paiement()
 
    frais = calculer_frais(net, mode)
 
    net_a_payer = net + frais
 
    if mode == "C":
        print("Le montant est inscrit au cahier du client.")
 
    afficher_recapitulatif(
        nombre_art,
        montant,
        remise,
        frais,
        net_a_payer
    )
 
 
# -------- LANCEMENT DU PROGRAMME --------
 
if __name__ == "__main__":
    main()
   




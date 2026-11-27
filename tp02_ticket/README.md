 5-File "/home/lethal_knight/Documents/COURS_S5/tp02_ticket/src/tp02_ticket/main.py", line 6, in <module>
 prix_unitaire = int(input("entrer le prix unitaire de l'article: \t"))
 ValueError: invalid literal for int() with base 10: '850,5'
 
 6- Oui le programme s'arrêe sur la ligne 10, Car sur prix_brute devient un string et sur la ligne 
 remise  = round(prix_brute * TAUX ) on multiplie une chaine de caractère par un flottant ce qui est impossible.
 


module = input("Entrer le nom du module \t")
note_cc = int(input("entrer la note de controle continue\t"))
note_projet = int(input("entre la note de projet\t"))
note_examen =int(input("entrer la note d'examen\t"))

moyenne = (note_cc * 0.2)+(note_projet * 0.2)+(note_examen*0.6)

print("="*30)
print("Module : \t",module)
print("Moyenne obtenue\t",moyenne)
if(moyenne <10):
	print("Non validé")
else : 
	print("validé")
	


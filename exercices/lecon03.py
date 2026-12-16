# Declaration des variables
prix_kilo_riz = 2500
kilos_riz = 3
prix_huile  = 4000
prix_unitaire_savon = 500
nombre_savons = 2
argent_poche = 20000
quantite = 3

# Calcules
prix_total_riz = prix_kilo_riz * kilos_riz
prix_total_savons = prix_unitaire_savon * nombre_savons
total_a_payer = prix_total_riz + prix_huile + prix_total_savons
argent_restant = argent_poche - total_a_payer
total_remise = total_a_payer / 2
total = quantite + 3

#Affichages
print(total_a_payer) # affiche 12500
print(argent_restant) # affiche 7500
print(total_remise) # affiche 6250.0

# Ici nous allons avoir 5750.0 la divion / donne toujours un nombre a virgule (float)
print(total_remise)

# Affichage des types
print(type(prix_total_riz))
print(type(total_remise))
print(type(quantite))
print(total)

